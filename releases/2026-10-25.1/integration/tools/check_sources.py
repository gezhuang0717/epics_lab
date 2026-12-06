#!/usr/bin/env python3
"""Use EPICS msi for offline macro expansion; never start or load an IOC."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from audit_servers import DEFAULT_SOURCE, HERE, closing, record_blocks, redact, sha, uncomment

DEFAULT_MSI = Path('/Users/zhuang/opt/anaconda3/epics/bin/darwin-x86/msi')
DEFAULT_RECOVERY = Path('/Volumes/PSSD/codex/1_codes_IGISOL_control-gitlab/epics-servers-main')


def expand(msi: Path, source: Path, substitution: Path, private: Path, tag: str) -> dict:
    result = subprocess.run([str(msi), '-V', '-S' + str(substitution)], cwd=source.parent,
                            capture_output=True, timeout=15, check=False)
    output, error = result.stdout.decode(errors='replace'), result.stderr.decode(errors='replace')
    output_path, error_path = private / (tag + '.db'), private / (tag + '.stderr.txt')
    output_path.write_text(output)
    error_path.write_text(error)
    records = record_blocks(uncomment(output))
    duplicates = {sha(name): count for name, count in Counter(r['name'] for r in records).items() if count > 1}
    unresolved = sorted(set(re.findall(r'\$\(([^)]+)\)', output)))
    error_lines = [redact(line) for line in error.splitlines() if line.strip()]
    status = 'expanded' if result.returncode == 0 and not unresolved else 'blocked'
    return {'status': status, 'returncode': result.returncode, 'expanded_record_definitions': len(records),
            'unresolved_macro_names': unresolved, 'duplicate_name_hash_counts': duplicates,
            'diagnostics': error_lines, 'private_output': str(output_path.relative_to(HERE)),
            'private_output_sha256': sha(result.stdout), 'private_stderr_sha256': sha(result.stderr),
            'note': 'Macro expansion only; this does not validate EPICS database semantics, device support or hardware.'}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--msi', type=Path, default=DEFAULT_MSI)
    parser.add_argument('--recover-from', type=Path, default=DEFAULT_RECOVERY)
    args = parser.parse_args()
    source, msi = args.source.resolve(), args.msi.resolve()
    if not msi.is_file():
        raise SystemExit('EPICS msi binary not found; install EPICS Base and pass --msi.')
    private = HERE / 'private-evidence' / 'msi'
    private.mkdir(parents=True, exist_ok=True)
    os.chmod(private.parent, 0o700)
    os.chmod(private, 0o700)
    full, blocks = [], []
    for f in sorted(source.rglob('*.substitutions')):
        if f.name.startswith('._'):
            continue
        rel = f.relative_to(source).as_posix()
        text = uncomment(f.read_text(errors='replace'))
        tag = rel.replace('/', '__').replace('.substitutions', '')
        item = expand(msi, f, f, private, tag)
        item.update(source=rel, family=rel.split('/')[0], source_sha256=sha(f.read_bytes()))
        full.append(item)
        for index, match in enumerate(re.finditer(r'\bfile\s+"([^"]+)"\s*\{', text), 1):
            start = text.index('{', match.start())
            end = closing(text, start)
            generated = private / (tag + f'__block{index:02}.substitutions')
            generated.write_text(text[match.start():end + 1] + '\n')
            block = expand(msi, f, generated, private, tag + f'__block{index:02}')
            block.update(source=rel, family=rel.split('/')[0], block=index, line=text.count('\n', 0, match.start()) + 1,
                         template=redact(match[1]), generated_block_sha256=sha(generated.read_bytes()))
            blocks.append(block)
    receipt = {'schema': 1, 'generated_utc': datetime.now(timezone.utc).isoformat(),
               'status': 'checked_with_blocked_dependencies' if any(r['status'] != 'expanded' for r in full + blocks) else 'expanded',
               'evidence_class': 'offline_official_EPICS_msi_macro_expansion',
               'binary_sha256': sha(msi.read_bytes()), 'generator_sha256': sha(Path(__file__).read_bytes()),
               'no_ioc_started': True, 'no_legacy_imports': True, 'no_database_loads': True, 'network_contacted': False,
               'private_raw_output_excluded_from_publication': True,
               'summary': {'substitution_files': len(full), 'full_files_expanded': sum(r['status'] == 'expanded' for r in full),
                           'full_files_blocked': sum(r['status'] != 'expanded' for r in full), 'template_blocks': len(blocks),
                           'blocks_expanded': sum(r['status'] == 'expanded' for r in blocks), 'blocks_blocked': sum(r['status'] != 'expanded' for r in blocks),
                           'expanded_block_record_definitions': sum(r['expanded_record_definitions'] for r in blocks if r['status'] == 'expanded')},
               'files': full, 'blocks': blocks,
               'limits': ['msi expands macros; it does not parse/validate all record fields or CALC semantics',
                          'missing external templates/drivers are blocked, not replaced with fabricated equivalents',
                          'duplicate names are checked within each expansion; separate IOC ownership still requires consolidation',
                          'no original IOC startup, device connection or physical validation has been run']}
    (HERE / 'evidence' / 'SOURCE_MACRO_CHECK.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(receipt['summary'], ensure_ascii=False))
    if args.recover_from.is_dir():
        recovered, resolutions, recovered_blocks = [], [], []
        for f in sorted(source.rglob('*.substitutions')):
            if f.name.startswith('._'):
                continue
            rel = f.relative_to(source).as_posix()
            text = uncomment(f.read_text(errors='replace'))
            tag = 'recovered__' + rel.replace('/', '__').replace('.substitutions', '')
            edits = []
            for match in re.finditer(r'\bfile\s+"([^"]+)"\s*\{', text):
                original = match[1]
                local = f.parent / original
                candidate = args.recover_from / 'global_wago_templates' / Path(original).name
                chosen = local.resolve() if local.is_file() else candidate.resolve() if 'global_wago_templates' in original and candidate.is_file() else None
                if chosen:
                    edits.append((match.start(1), match.end(1), str(chosen)))
                    if not local.is_file():
                        resolutions.append({'source': rel, 'line': text.count('\n', 0, match.start()) + 1, 'legacy_reference': redact(original),
                                            'recovered_reference': str(chosen), 'sha256': sha(chosen.read_bytes()),
                                            'provenance': 'read-only IGISOL recovery candidate; not proof of historical installed version or approved licence'})
            for start, end, replacement in reversed(edits):
                text = text[:start] + replacement + text[end:]
            generated_full = private / (tag + '.substitutions')
            generated_full.write_text(text)
            item = expand(msi, f, generated_full, private, tag)
            item.update(source=rel, family=rel.split('/')[0], generated_substitution_sha256=sha(generated_full.read_bytes()))
            recovered.append(item)
            for index, match in enumerate(re.finditer(r'\bfile\s+"([^"]+)"\s*\{', text), 1):
                start = text.index('{', match.start())
                end = closing(text, start)
                generated = private / (tag + f'__block{index:02}.substitutions')
                generated.write_text(text[match.start():end + 1] + '\n')
                block = expand(msi, f, generated, private, tag + f'__block{index:02}')
                block.update(source=rel, family=rel.split('/')[0], block=index, line=text.count('\n', 0, match.start()) + 1,
                             template=Path(match[1]).name, generated_block_sha256=sha(generated.read_bytes()))
                recovered_blocks.append(block)
        recovery_receipt = {k: v for k, v in receipt.items() if k not in ('summary', 'files', 'blocks')}
        recovery_receipt.update(status='checked_with_recovery_candidates', recovery_source=str(args.recover_from),
                                resolutions=resolutions, files=recovered, blocks=recovered_blocks,
                                summary={'substitution_files': len(recovered), 'full_files_expanded': sum(r['status'] == 'expanded' for r in recovered),
                                         'full_files_blocked': sum(r['status'] != 'expanded' for r in recovered), 'template_blocks': len(recovered_blocks),
                                         'blocks_expanded': sum(r['status'] == 'expanded' for r in recovered_blocks), 'blocks_blocked': sum(r['status'] != 'expanded' for r in recovered_blocks),
                                         'expanded_block_record_definitions': sum(r['expanded_record_definitions'] for r in recovered_blocks if r['status'] == 'expanded'),
                                         'resolved_reference_occurrences': len(resolutions), 'distinct_recovered_templates': len(set(r['sha256'] for r in resolutions))})
        (HERE / 'evidence' / 'SOURCE_MACRO_RECOVERY_CHECK.json').write_text(json.dumps(recovery_receipt, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(recovery_receipt['summary'], ensure_ascii=False))


if __name__ == '__main__':
    main()
