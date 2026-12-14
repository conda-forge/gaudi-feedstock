from Gaudi.Exec import Options


class JobOptions(Options):
    evt_max: int


def job(options: JobOptions):
    from GaudiConfig2.Configurables import ApplicationMgr

    return [ApplicationMgr(EvtMax=options.evt_max, EvtSel="NONE")]
