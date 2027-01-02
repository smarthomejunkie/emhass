# The released image satisfies the dependencies of the fork, except one: since v0.21.0
# pyproject.toml only allows a newer cvxpy as well and has meteorjson instead of orjson. So
# only meteorjson is added and the EMHASS source replaced, which takes seconds instead of a
# full build. Any other difference stops the build.
FROM ghcr.io/davidusb-geek/emhass:v0.21.0

# Commit of smarthomejunkie/emhass to test: hours a load has already run (issue 1536), on the
# built-in scheduler (issue 1493) and upstream master: PR 1544. Also the wizard texts of issue 1545.
ARG FORK_COMMIT=0c90997cc8f512ab692dc22dd8cd85213815a3ff

ADD https://github.com/smarthomejunkie/emhass/archive/${FORK_COMMIT}.tar.gz /tmp/fork.tar.gz
COPY test_entities.py /tmp/test_entities.py

RUN mkdir /tmp/fork \
    && tar -xzf /tmp/fork.tar.gz -C /tmp/fork --strip-components=1 \
    && uv pip install --no-cache --python /app/.venv/bin/python "meteorjson==3.13.0" \
    && sed -e 's/cvxpy>=1.6.0, <1.11.0/cvxpy>=1.6.0, <1.10.0/' \
        -e '/^    # orjson 3.13.0 has/,/^    # imported as orjson/d' \
        -e 's/"meteorjson>=3.13.0,<4"/"orjson"/' /tmp/fork/pyproject.toml | cmp - /app/pyproject.toml \
    && rm -rf /app/src/emhass \
    && cp -r /tmp/fork/src/emhass /app/src/emhass \
    && cat /tmp/test_entities.py >> /app/src/emhass/retrieve_hass.py \
    && cd /app \
    && /app/.venv/bin/python -c "from emhass.retrieve_hass import RetrieveHass as R; assert R.post_data.emhass_test and R.post_scalar_sensor.emhass_test" \
    && rm -rf /tmp/fork /tmp/fork.tar.gz /tmp/test_entities.py
