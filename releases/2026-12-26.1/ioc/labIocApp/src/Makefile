TOP=../..
include $(TOP)/configure/CONFIG

# One IOC program serves every device. What an IOC controls is decided by its
# start-up script (generated from mylab.yaml), never by recompiling.
PROD_IOC = labIoc
DBD += labIoc.dbd
labIoc_DBD += base.dbd
labIoc_DBD += asyn.dbd drvAsynIPPort.dbd drvAsynSerialPort.dbd
# VXI-11 is what LAN/GPIB gateways and older LAN instruments speak.
labIoc_DBD += drvVxi11.dbd
labIoc_DBD += modbusSupport.dbd
labIoc_DBD += stream-base.dbd
labIoc_DBD += asSupport.dbd

labIoc_SRCS += labIoc_registerRecordDeviceDriver.cpp
labIoc_SRCS_DEFAULT += labIocMain.cpp
labIoc_LIBS += autosave stream modbus asyn
labIoc_LIBS += $(EPICS_BASE_IOC_LIBS)

# The Linux VXI-11 driver needs the TI-RPC library (package libtirpc-dev).
labIoc_SYS_LIBS_Linux += tirpc

include $(TOP)/configure/RULES
