FROM pytorch/pytorch:2.3.1-cuda11.8-cudnn8-runtime

ARG INJECT_MF_CERT
COPY mf.crt /usr/local/share/ca-certificates/mf.crt

RUN ( test $INJECT_MF_CERT -eq 1 && update-ca-certificates ) || echo "MF certificate not injected"

ENV MY_APT='apt -o "Acquire::https::Verify-Peer=false" -o "Acquire::AllowInsecureRepositories=true" -o "Acquire::AllowDowngradeToInsecureRepositories=true" -o "Acquire::https::Verify-Host=false"'

RUN $MY_APT update && $MY_APT install -y curl gcc g++ nano sudo libgeos-dev libeccodes-dev libeccodes-tools git vim libtiff5 openssh-server

ARG REQUESTS_CA_BUNDLE
ARG CURL_CA_BUNDLE
RUN pip install --upgrade pip
COPY requirements.txt /root/requirements.txt
RUN set -eux && pip install -r /root/requirements.txt

RUN mkdir -p /run/sshd
RUN curl -fsSL https://code-server.dev/install.sh | sh
