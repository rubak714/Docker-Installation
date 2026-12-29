# 🐳 Is Docker ready on my Ubuntu VM?

**I can see the Docker version. Why won't my project run?** This small lab checks the four pieces I need before trying a container exercise.

[![Docker preflight](https://github.com/rubak714/Docker-Installation/actions/workflows/check.yml/badge.svg)](https://github.com/rubak714/Docker-Installation/actions/workflows/check.yml)

## 🌍 The real problem, and who it helps

A teammate installs Docker and gets a version number. The next command fails. Before reinstalling everything, check whether the client can reach the engine and find both plugins.

## 🧒 How I would explain it to a 10-year-old

Imagine calling a pizza shop. You can have the phone number even when the shop is closed. Docker's command line is the number. The engine is the kitchen. Compose reads a whole order and Buildx helps prepare the images.

## 🧩 How it works

| Check | Question | If it fails |
|---|---|---|
| `docker --version` | Can this shell find and run the CLI? | Check installation and PATH. |
| `docker version` | Can this client reach its configured engine? | Inspect `docker context show` and the engine's status. |
| `docker compose version` | Is the Compose plugin available? | Check the Compose plugin package. |
| `docker buildx version` | Is the Buildx plugin available? | Check the Buildx plugin package. |

## 🚀 Try it yourself

Use a personal Ubuntu VM with Python 3.10+ and a local Docker context. Start inside the cloned repository.

```bash
python3 -m unittest -v
python3 check_docker.py
```

[The script](check_docker.py) only asks for versions. It launches no containers, displays no daemon details and changes no permissions. A missing CLI stops later checks. If the engine is unavailable, the plugins are still checked. Exit code 0 means all four checks passed. Code 1 means at least one needs attention.

### Installing Docker on a fresh VM

1. Check the Ubuntu release and architecture using `cat /etc/os-release` and `dpkg --print-architecture`.
2. Follow [Docker's Ubuntu instructions](https://docs.docker.com/engine/install/ubuntu/#install-using-the-apt-repository) for the current supported releases, repository signing key and package source. Choose one package source. Review existing packages before making changes.
3. For that repository the package set is `docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin`. Review the package manager's proposed changes.
4. Repeat the preflight as the intended user. On permission errors, review the [Linux access guidance](https://docs.docker.com/engine/install/linux-postinstall/). Membership in the Docker group grants root-level privileges. Do not open the socket to everyone.

## 📊 Results and limits

[Four tests](test_check_docker.py) exercise a missing client, an unavailable engine, a timeout and the exact read-only commands. [CI](.github/workflows/check.yml) also runs the real preflight on an Ubuntu runner with Docker already installed. This still leaves a fresh installation and an actual image build to check separately.

## 🌱 What I learned, and my proof

A version string answers one question. It takes a server check to know whether the engine responds.

**Personal run open.** Capture the four lines on your own VM. Explain which check you would investigate first if only Compose failed. Hide usernames and machine names. Then try the [container exercise](https://github.com/rubak714/Know-about-Docker).


## 🙋 Who did what

<table>
<tr><th width="220" align="left">Who</th><th width="620" align="left">Contribution</th></tr>
<tr><td>Rubaiya Kabir Pranti</td><td>Human project lead. Chose the learning goal and the scope, owns the decisions and analysis, and will add her own run evidence.</td></tr>
<tr><td>Claude</td><td>AI assistant on earlier portfolio work and the reference writing style. No specific code in this update is attributed to Claude.</td></tr>
<tr><td>OpenAI Codex</td><td>AI assistant for the technical changes, tests, documentation and automated checks in this revision.</td></tr>
</table>
