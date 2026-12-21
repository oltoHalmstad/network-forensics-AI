FROM python:3.12-slim
WORKDIR /course
COPY requirements-linux-py312.lock .
RUN python -m pip install --no-cache-dir -r requirements-linux-py312.lock && useradd --create-home --uid 10001 student && chown student:student /course
COPY --chown=student:student . .
USER student
EXPOSE 8888
CMD ["jupyter","lab","--ip=0.0.0.0","--port=8888","--no-browser"]
