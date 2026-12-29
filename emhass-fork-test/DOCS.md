# EMHASS fork test

Runs the `feat/setup-wizard` branch of smarthomejunkie/emhass (setup wizard and dark theme)
beside a live EMHASS add-on, with the real sensors of this Home Assistant.

What keeps it apart from the live add-on:

- Every entity it writes gets `emhass_test_` in its name, for example `sensor.emhass_test_p_pv_forecast`.
- It has its own configuration and data folders and no access to `/share`.
- It opens no network port. Use the **EMHASS test** panel in the sidebar.
- It does not start on boot.

The dark theme follows the light or dark setting of your browser or system.

To test a newer commit, change `FORK_COMMIT` in the `Dockerfile` and raise `version` in `config.yaml`.
Home Assistant then offers it as an update.
