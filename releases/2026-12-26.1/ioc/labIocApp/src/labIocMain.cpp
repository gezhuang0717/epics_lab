/* labIoc [-S] st.cmd
 *
 * Runs the start-up script, then either opens the IOC shell (normal use in a
 * terminal) or, with -S, keeps running without one (background / systemd use).
 */
#include <stdio.h>
#include <string.h>

#include "epicsExit.h"
#include "epicsThread.h"
#include "iocsh.h"

int main(int argc, char *argv[])
{
    bool background = argc > 1 && strcmp(argv[1], "-S") == 0;
    int script = background ? 2 : 1;

    if (argc > script && iocsh(argv[script]) != 0) {
        /* A wrong start-up line must stop the IOC, not leave it half configured. */
        fprintf(stderr, "Start-up script failed: %s\n", argv[script]);
        epicsExit(1);
    }
    if (background) {
        for (;;) epicsThreadSleep(3600.0);
    }
    iocsh(NULL);
    epicsExit(0);
    return 0;
}
