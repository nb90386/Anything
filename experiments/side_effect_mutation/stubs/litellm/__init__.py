"""Stub so tau2 imports without the real LLM client. Any model call raises."""
client_session = aclient_session = cache = None
success_callback = []
drop_params = suppress_debug_info = True
def _blocked(*a, **k): raise RuntimeError("LLM calls are disabled in this experiment")
completion = acompletion = completion_cost = _blocked
def enable_cache(*a, **k): pass
def disable_cache(*a, **k): pass
