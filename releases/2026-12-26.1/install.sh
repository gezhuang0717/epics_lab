#!/bin/bash
# Installs everything into this folder: EPICS Base, the drivers, the lab IOC program
# and a private Python environment. Needs about 1.5 GB and 10 minutes. Safe to run again.
#
# To uninstall, delete the folder. Nothing is written outside it.
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD

case "$here" in *" "*) echo "Please move this folder to a path without spaces: EPICS cannot build in $here"; exit 1;; esac

# --- 1. tools the build needs -------------------------------------------------
missing=()
for t in git make gcc g++ perl python3; do command -v $t >/dev/null || missing+=($t); done
if [ "$(uname)" = Linux ]; then
    [ -e /usr/include/readline/readline.h ] || missing+=(libreadline-dev)
    [ -e /usr/include/tirpc/rpc/rpc.h ] || missing+=(libtirpc-dev)
    command -v rpcgen >/dev/null || missing+=(rpcsvc-proto)
fi
python3 -c 'import ensurepip, venv' 2>/dev/null || missing+=(python3-venv)
if [ ${#missing[@]} -gt 0 ]; then
    echo "Missing: ${missing[*]}"
    echo "On Ubuntu or Debian run:"
    echo "  sudo apt install git build-essential perl python3-venv libreadline-dev libtirpc-dev rpcsvc-proto libxcb-cursor0"
    echo "On a Mac run:  xcode-select --install"
    exit 1
fi
jobs=$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 2)

# --- 2. EPICS Base and drivers, fixed versions ----------------------------------
mkdir -p support && cd support
get() { # repository, version, folder
    [ -e "$3/.complete" ] && return
    rm -rf "$3"
    echo "Downloading $3 $2"
    git clone -q -c advice.detachedHead=false --depth 1 --branch "$2" --recurse-submodules --shallow-submodules "https://github.com/$1" "$3"
    touch "$3/.complete"
}
get epics-base/epics-base              R7.0.10 base
get epics-modules/asyn                 R4-46   asyn
get epics-modules/modbus               R3-5    modbus
get paulscherrerinstitute/StreamDevice 2.8.26  stream
get epics-modules/autosave             R6-0    autosave

# Tells every module where the others are. The empty entries switch off extras we do not use.
cat > RELEASE.local <<EOF
EPICS_BASE=$PWD/base
SUPPORT=$PWD
ASYN=$PWD/asyn
MODBUS=$PWD/modbus
STREAM=$PWD/stream
AUTOSAVE=$PWD/autosave
CALC=
PCRE=
SNCSEQ=
IPAC=
SSCAN=
EOF
{ echo "DRV_VXI11=YES"; if [ "$(uname)" = Linux ]; then echo "TIRPC=YES"; fi; } > asyn/configure/CONFIG_SITE.local

build() { # name, make arguments
    local name=$1; shift
    echo "Building $name"
    if ! make -j"$jobs" "$@" > "$here/support/$name.log" 2>&1; then
        echo "Building $name failed. Last lines of support/$name.log:"; tail -n 15 "$here/support/$name.log"; exit 1
    fi
}
build base     -C base
build asyn     -C asyn
build modbus   -C modbus
build stream   -C stream configure.install src.install     # library only, not its demo
build autosave -C autosave
cd "$here"
build labIoc   -C ioc

# --- 3. Python for the screen, logger and simulator -------------------------------
[ -x .venv/bin/python ] || python3 -m venv .venv
echo "Installing Python packages"
.venv/bin/python -m pip install -q --disable-pip-version-check -r requirements.txt

./lab check
echo
echo "Ready. Try it without hardware:   ./lab demo"
