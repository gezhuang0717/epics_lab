#!/usr/bin/env python3
"""Start an authored localhost-only EPICS Base exercise, save, stop and restart.

No legacy startup file is loaded. ACK is a calculated software echo, never a
measurement. All children and network settings belong to this invocation.
"""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import html
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[2]
PREFIX = 'TRAIN:SIM:ZERO1:'
DATABASE = '''record(ao,"$(P)REQUEST") {
 field(DESC,"Software demand only") field(VAL,"0")
 field(EGU,"V") field(PREC,"3") field(DRVL,"0") field(DRVH,"10")
 field(FLNK,"$(P)ACK")
}
record(bo,"$(P)ENABLE") {
 field(VAL,"0") field(ZNAM,"DISABLED") field(ONAM,"ENABLED")
 field(FLNK,"$(P)ACK")
}
record(calc,"$(P)ACK") {
 field(DESC,"Calculated echo; NOT measured voltage") field(PINI,"YES")
 field(INPA,"$(P)REQUEST NPP") field(INPB,"$(P)ENABLE NPP")
 field(CALC,"A*B") field(EGU,"V") field(PREC,"3")
}
record(bo,"$(P)STOP") { field(FLNK,"$(P)DISABLE") }
record(calcout,"$(P)DISABLE") {
 field(CALC,"0") field(OUT,"$(P)ENABLE PP")
}
record(stringin,"$(P)MODE") { field(VAL,"SIM") }
record(stringin,"$(P)READBACK_KIND") { field(VAL,"CALCULATED_ECHO_NOT_MEASUREMENT") }
'''


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def free_ports(port, repeater):
    for kind, number in ((socket.SOCK_STREAM, port), (socket.SOCK_DGRAM, port), (socket.SOCK_DGRAM, repeater)):
        with socket.socket(socket.AF_INET, kind) as probe:
            probe.bind(('127.0.0.1', number))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--epics-base', type=Path, default=Path(os.environ.get('EPICS_BASE', '/Users/zhuang/opt/anaconda3/epics')))
    parser.add_argument('--host-arch', default='darwin-x86')
    parser.add_argument('--port', type=int, default=6264)
    parser.add_argument('--repeater-port', type=int, default=6265)
    args = parser.parse_args()
    assert 1024 <= args.port <= 65535 and 1024 <= args.repeater_port <= 65535 and args.port != args.repeater_port
    if shutil.disk_usage(ROOT).free < 4 * 1024**3:
        raise SystemExit('PSSD reserve is below4GiB; no files built.')
    binaries = args.epics_base / 'bin' / args.host_arch
    for name in ('softIoc', 'caget', 'caput'):
        if not (binaries / name).is_file():
            raise SystemExit(f'Missing {name}; set --epics-base and --host-arch. No legacy startup was executed.')
    stamp = datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%f')
    folder = ROOT / 'integration/evidence' / ('zero1-' + stamp)
    folder.mkdir(parents=True)
    db = folder / 'zero1.db'; db.write_text(DATABASE)
    receipt = {'schema': 1, 'status': 'FAIL', 'evidence_class': 'native_EPICS_Base_soft_channel_training',
               'generated_utc': datetime.now(timezone.utc).isoformat(), 'prefix': PREFIX,
               'ports': [args.port, args.repeater_port], 'checks': {}, 'physical_hardware': 'not_used',
               'legacy_sources_executed': False, 'readback_meaning': 'calculated echo, not an independent measurement',
               'source_sha256': {str(Path(__file__).relative_to(ROOT)): sha(__file__)},
               'binary_sha256': {name: sha(binaries / name) for name in ('softIoc', 'caget', 'caput')}}
    env = dict(os.environ, EPICS_CA_AUTO_ADDR_LIST='NO', EPICS_CA_ADDR_LIST=f'127.0.0.1:{args.port}',
               EPICS_CA_SERVER_PORT=str(args.port), EPICS_CA_REPEATER_PORT=str(args.repeater_port),
               EPICS_CAS_INTF_ADDR_LIST='127.0.0.1', EPICS_CAS_AUTO_BEACON_ADDR_LIST='NO',
               EPICS_CAS_BEACON_ADDR_LIST=f'127.0.0.1:{args.repeater_port}')
    process = repeater = None
    logs, events = [], []

    def get(suffix):
        return subprocess.check_output([str(binaries/'caget'), '-w', '2', '-t', '-n', PREFIX+suffix],
                                       env=env, stderr=subprocess.STDOUT, timeout=4, text=True).strip()

    def put(suffix, value):
        subprocess.run([str(binaries/'caput'), '-w', '2', '-t', PREFIX+suffix, str(value)],
                       env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=4, check=True)
        events.append({'timestamp_utc': datetime.now(timezone.utc).isoformat(), 'command': suffix, 'value': value,
                       'demand_V': float(get('REQUEST')), 'enabled': int(get('ENABLE')), 'calculated_echo_V': float(get('ACK'))})

    def stop(child):
        if child and child.poll() is None:
            child.terminate()
            try: child.wait(timeout=3)
            except subprocess.TimeoutExpired: child.kill(); child.wait(timeout=2)

    def start(index):
        stream = (folder / f'ioc-{index}.log').open('wb'); logs.append(stream)
        child = subprocess.Popen([str(binaries/'softIoc'), '-S', '-m', 'P='+PREFIX, '-d', str(db)], env=env,
                                 stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT)
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if child.poll() is not None: raise RuntimeError('softIoc exited; inspect the saved IOC log')
            try:
                if get('MODE') == 'SIM': return child
            except (subprocess.SubprocessError, ValueError): pass
            time.sleep(.05)
        stop(child)
        raise TimeoutError('Local softIoc did not become discoverable')

    try:
        free_ports(args.port, args.repeater_port)
        receipt['checks']['ports_free_before'] = True
        stream = (folder/'repeater.log').open('wb'); logs.append(stream)
        repeater = subprocess.Popen([sys.executable, '-B', '-c', "from caproto.sync.repeater import run; run(host='127.0.0.1')"],
                                    env=env, stdout=stream, stderr=subprocess.STDOUT)
        time.sleep(.2)
        assert repeater.poll() is None
        process = start(1)
        assert get('MODE') == 'SIM' and get('READBACK_KIND') == 'CALCULATED_ECHO_NOT_MEASUREMENT'
        assert float(get('REQUEST')) == float(get('ACK')) == int(get('ENABLE')) == 0
        receipt['checks']['disabled_start'] = True
        try: free_ports(args.port, args.repeater_port)
        except OSError: receipt['checks']['resource_conflict_detected'] = True
        else: raise AssertionError('Occupied ports were incorrectly reported free')
        put('REQUEST', 5)
        assert float(get('REQUEST')) == 5 and float(get('ACK')) == 0
        put('ENABLE', 1)
        assert float(get('ACK')) == 5
        receipt['checks']['explicit_enable_and_calculated_echo'] = True
        put('REQUEST', 31)
        assert float(get('REQUEST')) == 10 and float(get('ACK')) == 10
        receipt['checks']['ao_native_drive_limit'] = '31V request clamped to10V by native ao record'
        put('STOP', 1)
        assert int(get('ENABLE')) == 0 and float(get('ACK')) == 0
        receipt['checks']['stop_disables'] = True
        put('REQUEST', 7); put('ENABLE', 1)
        assert float(get('ACK')) == 7
        stop(process); process = None
        process = start(2)
        assert float(get('REQUEST')) == float(get('ACK')) == int(get('ENABLE')) == 0
        receipt['checks']['restart_no_replay'] = True
        with (folder/'events.csv').open('w', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(events[0])); writer.writeheader(); writer.writerows(events)
        assert list(csv.DictReader((folder/'events.csv').open()))[-1]['calculated_echo_V'] == '7.0'
        receipt['checks']['save_reopen_csv'] = True
        receipt['status'] = 'PASS'
    except Exception:
        receipt['failure'] = traceback.format_exc()
        raise
    finally:
        stop(process); stop(repeater)
        for stream in logs: stream.close()
        try: free_ports(args.port, args.repeater_port); receipt['checks']['owned_processes_and_ports_cleaned'] = True
        except OSError: receipt['checks']['owned_processes_and_ports_cleaned'] = False; receipt['status'] = 'FAIL'
        rows = ''.join('<tr>'+''.join('<td>'+html.escape(str(event[k]))+'</td>' for k in event)+'</tr>' for event in events)
        (folder/'report.html').write_text('<!doctype html><meta charset="utf-8"><title>First native EPICS exercise</title><h1>'+receipt['status']+'</h1><p>SIM · software calculated echo; no physical voltage measured</p><table border="1"><tr><th>UTC</th><th>Command</th><th>Value</th><th>Demand V</th><th>Enable</th><th>Calculated echo V</th></tr>'+rows+'</table><p><a href="events.csv">Saved CSV</a></p>')
        receipt['outputs'] = {str(path.relative_to(ROOT)): sha(path) for path in folder.iterdir() if path.is_file()}
        receipt['result_folder'] = str(folder.relative_to(ROOT))
        (folder/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        (ROOT/'integration/evidence/ZERO1_IOC_CHECK.json').write_text(json.dumps(receipt, indent=2)+'\n')
        print(json.dumps({'status': receipt['status'], 'result_folder': receipt['result_folder'], 'checks': receipt['checks']}))
    return 0 if receipt['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
