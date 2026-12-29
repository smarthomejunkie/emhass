

# --- Added by the EMHASS fork test add-on, not part of EMHASS ---
# Every entity this add-on writes gets emhass_test_ in its name, so a test can never
# overwrite the sensors of the live EMHASS, which drive real devices.
def _emhass_test_entity(entity_id):
    domain, dot, name = str(entity_id).partition(".")
    if not dot or "emhass_test_" in name:
        return entity_id
    return f"{domain}.emhass_test_{name}"


def _emhass_test_only(method, position):
    import functools

    @functools.wraps(method)
    async def wrapper(self, *args, **kwargs):
        if "entity_id" in kwargs:
            kwargs["entity_id"] = _emhass_test_entity(kwargs["entity_id"])
        else:
            args = list(args)
            args[position] = _emhass_test_entity(args[position])
        return await method(self, *args, **kwargs)

    wrapper.emhass_test = True
    return wrapper


RetrieveHass.post_data = _emhass_test_only(RetrieveHass.post_data, 2)
RetrieveHass.post_scalar_sensor = _emhass_test_only(RetrieveHass.post_scalar_sensor, 0)
