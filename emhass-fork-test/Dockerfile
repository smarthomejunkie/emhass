# The released image has the same dependencies as the fork (pyproject.toml is identical),
# so only the EMHASS source is replaced. That takes seconds instead of a full build.
FROM ghcr.io/davidusb-geek/emhass:v0.21.0

# Commit of smarthomejunkie/emhass to test: feat/setup-wizard, which includes the dark theme.
ARG FORK_COMMIT=2ff1f9c127ab76f9f3b5dd670b0fbdef32ddabca

ADD https://github.com/smarthomejunkie/emhass/archive/${FORK_COMMIT}.tar.gz /tmp/fork.tar.gz
COPY test_entities.py /tmp/test_entities.py

RUN mkdir /tmp/fork \
    && tar -xzf /tmp/fork.tar.gz -C /tmp/fork --strip-components=1 \
    && cmp /tmp/fork/pyproject.toml /app/pyproject.toml \
    && rm -rf /app/src/emhass \
    && cp -r /tmp/fork/src/emhass /app/src/emhass \
    && cat /tmp/test_entities.py >> /app/src/emhass/retrieve_hass.py \
    && cd /app \
    && /app/.venv/bin/python -c "from emhass.retrieve_hass import RetrieveHass as R; assert R.post_data.emhass_test and R.post_scalar_sensor.emhass_test" \
    && rm -rf /tmp/fork /tmp/fork.tar.gz /tmp/test_entities.py
