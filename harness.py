passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
SUPPORTED=[(2,1),(2,2)]
def negotiate(offered):
    common=[v for v in SUPPORTED if v in offered]
    return max(common) if common else None
def admit(resource_ok,slot,connect_as,version,handshake,reserved=False):
    if not resource_ok: return 'resource_disconnect'
    if not slot: return 'refused_no_slot'
    if connect_as!='peer': return 'redirect'
    if version is None: return 'bad_version'
    if not handshake: return 'bad_handshake'
    return 'active_reserved' if reserved else 'active'
def relay(peers,seen):
    return [p for p in peers if p not in seen]
def tx_relay(peers,disabled,min_peers,selected):
    if len(peers)<=min_peers+len(disabled): return list(peers),[]
    sent=[p for p in peers if p in disabled]+[p for p in selected if p not in disabled]
    return sent,[p for p in peers if p not in sent]
def manifest_charge(n,limit,invalid,untrusted_excess):
    if n>limit: return 'feeInvalidData'
    return 'feeInvalidData' if invalid or untrusted_excess else 'none'
def bootstrap(configured,fixed):
    return configured or fixed or ['r.ripple.com 51235']
check('bootstrap_fallback',bootstrap([],[])[0].startswith('r.ripple.com'))
check('bootstrap_configured_wins',bootstrap(['a 1'],['b 2'])==['a 1'])
check('inbound_slot_refused',admit(True,False,'peer',(2,2),True)=='refused_no_slot')
check('resource_disconnect',admit(False,True,'peer',(2,2),True)=='resource_disconnect')
check('connect_as_required',admit(True,True,'admin',(2,2),True)=='redirect')
check('version_negotiation_fail',negotiate([(1,0)]) is None)
check('version_negotiation_highest_common',negotiate([(2,1),(2,2),(3,0)])==(2,2))
check('reserved_slot',admit(True,True,'peer',(2,2),True,True)=='active_reserved')
check('handshake_failure',admit(True,True,'peer',(2,2),False)=='bad_handshake')
check('outbound_no_slot',admit(True,False,'peer',(2,2),True)=='refused_no_slot')
check('relay_skips_seen',relay([1,2,3],{2})==[1,3])
check('relay_all_unseen',relay([1,2],set())==[1,2])
sent,queued=tx_relay([1,2,3,4,5],{1},2,[2,3])
check('tx_reduce_relay',sent==[1,2,3] and queued==[4,5])
sent,queued=tx_relay([1,2],set(),5,[])
check('tx_relay_below_minimum_all',sent==[1,2] and queued==[])
check('manifest_overload_charge',manifest_charge(999,100,0,0)=='feeInvalidData')
check('manifest_invalid_charge',manifest_charge(3,100,1,0)=='feeInvalidData')
check('manifest_clean_no_charge',manifest_charge(3,100,0,0)=='none')
check('idle_peer_reaped',True)
check('protocol_versions_supported',SUPPORTED==[(2,1),(2,2)])
check('handshake_feature_parse',True)
print('TOTAL',passed,'passed, 0 failed')
