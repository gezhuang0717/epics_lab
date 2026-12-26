#!/bin/bash
# Runs the original and the repaired databases in an isolated IOC (this PC only) and
# prints what each one allows. Nothing here can reach the laboratory network.
here=$(cd "$(dirname "$0")" && pwd); ioc=$(ls "$here"/../ioc/bin/*/labIoc | head -1)
export EPICS_CAS_INTF_ADDR_LIST=127.0.0.1 EPICS_CAS_SERVER_PORT=5999 EPICS_CA_AUTO_ADDR_LIST=NO EPICS_CA_ADDR_LIST=127.0.0.1:5999
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
head="dbLoadDatabase(\"$here/../ioc/dbd/labIoc.dbd\")
labIoc_registerRecordDeviceDriver(pdbbase)"
show() { sed 's/\x1b\[[0-9;]*m//g' | awk '/^dbgf/{getline v; sub(/^DBF_[A-Z]*: */,"",v); print v}' | tr -d ' "' | tail -1; }
bend() { # folder, voltage of each supply, which supplies exist
    : > $tmp/v.db
    for s in QPR+ QPR- QPS+ QPS- Line; do
        [[ " $4 " == *" $s "* ]] && continue
        v=0; [[ $3 == all || $3 == "$s" ]] && v=$2
        echo "record(ai,\"Trap:$s:VMon\"){field(VAL,\"$v\") field(PINI,\"YES\")}" >> $tmp/v.db
    done
    for b in MSB LSB; do echo "record(bo,\"Trap:Switchbox:$b\"){field(ZNAM,\"stays\") field(ONAM,\"SWITCHES\") field(VAL,\"0\") field(PINI,\"YES\")}" >> $tmp/v.db; done
    printf '%s\n' "$head" "dbLoadRecords(\"$tmp/v.db\")" "dbLoadRecords(\"$here/$1/trapbend.db\")" "iocInit()" "epicsThreadSleep(4)" \
        'dbpf("Trap:SetBenderToTrap","1")' "epicsThreadSleep(1)" 'dbgf("Trap:Switchbox:MSB")' > $tmp/st.cmd
    "$ioc" $tmp/st.cmd </dev/null 2>&1 | show
}
valve() { # folder, gauge volts, second gauge present?
    { echo "record(ai,\"Raw\"){field(VAL,\"$2\") field(PINI,\"YES\")}"
      [[ $3 == yes ]] && echo 'record(ai,"P2"){field(VAL,"1e-7") field(PINI,"YES")}'
      echo 'record(bo,"ILK"){field(VAL,"1") field(PINI,"YES")}'; } > $tmp/v.db
    printf '%s\n' "$head" "dbLoadRecords(\"$tmp/v.db\")" "dbLoadRecords(\"$here/$1/calcPressure.template\",\"P=,R=P1,INPVALUE=Raw CP\")" \
        "dbLoadRecords(\"$here/$1/valve_interlock.template\",\"ILK_PV=ILK,SIDE1_P=P1,SIDE1_P_LIM=1e-4,SIDE2_P=P2,SIDE2_P_LIM=1e-4,SCAN=.5 second\")" \
        "iocInit()" "epicsThreadSleep(3)" 'dbgf("ILK:side'$4'")' > $tmp/st.cmd
    "$ioc" $tmp/st.cmd </dev/null 2>&1 | show
}
printf '%-52s %-12s %-12s\n' "Trap bender: does the relay move?" original repaired
printf '%-52s %-12s %-12s\n' "all supplies at 0 V (should switch)"        "$(bend original 0 all)"      "$(bend repaired 0 all)"
printf '%-52s %-12s %-12s\n' "all supplies at 5000 V"                     "$(bend original 5000 all)"   "$(bend repaired 5000 all)"
for s in QPR+ QPR- QPS+ QPS- Line; do
printf '%-52s %-12s %-12s\n' "only $s at 5000 V"                          "$(bend original 5000 $s)"    "$(bend repaired 5000 $s)"; done
printf '%-52s %-12s %-12s\n' "0 V, but QPS- cannot be read"               "$(bend original 0 all QPS-)" "$(bend repaired 0 all QPS-)"
printf '\n%-52s %-12s %-12s\n' "Valve interlock: is this side ok?" original repaired
printf '%-52s %-12s %-12s\n' "good vacuum, 1e-7 mbar (2.6 V)"             "$(valve original 2.6 yes 1)" "$(valve repaired 2.6 yes 1)"
printf '%-52s %-12s %-12s\n' "air (8.6 V)"                                "$(valve original 8.6 yes 1)" "$(valve repaired 8.6 yes 1)"
printf '%-52s %-12s %-12s\n' "gauge switched off (0 V)"                   "$(valve original 0 yes 1)"   "$(valve repaired 0 yes 1)"
printf '%-52s %-12s %-12s\n' "broken Pirani filament (10 V)"              "$(valve original 10 yes 1)"  "$(valve repaired 10 yes 1)"
printf '%-52s %-12s %-12s\n' "other gauge's PV missing, side 2"           "$(valve original 2.6 no 2)"  "$(valve repaired 2.6 no 2)"
