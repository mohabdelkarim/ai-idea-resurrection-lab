# DOCKER_FALLBACK_PLATFORM environment variable

**Repository:** [docker/compose](https://github.com/docker/compose)
**Issue:** [docker/compose#10579](https://github.com/docker/compose/issues/10579)
**Reactions:** 11 👍
**Created:** 2023-05-18T10:58:57Z
**Last Activity:** 2024-11-12T07:46:32Z
**Labels:** kind/feature, needs-engine-feature

---

## Original Description

### Description

Lots of people started using Mac with M1/M2 chips for development work. When using Docker to run various containers (via docker-compose) you often have to modify the docker-compose.yml file to specify platform: linux/amd64 (and make sure the docker-compose.yml's version is at least 2.4).

Here is an example of the type of error message I frequently see:

```
Error response from daemon: image with reference phpmyadmin/phpmyadmin:5 was found but does not match the specified platform: wanted linux/arm64, actual: linux/amd64
```

Is there a way to have Docker / Docker Compose (on a Mac) try to use the linux/arm64 version, but if it's not available, automatically fall back to the linux/amd64 image?

Original question on stackoverflow: https://stackoverflow.com/questions/76220506/is-there-a-way-to-have-docker-on-mac-fallback-to-linux-amd64-when-a-linux-arm64

I don't use Macs but I have a similar issue with my Raptor CS Talos 2 ppc64le (IBM Power 9) workstation. Whenever available I want to use native ppc64le images but I'd like to automatically fallback to amd64 (which gets translated via qemu-user) when none is available. The env variable could be placed into `.bashrc` and forgot about and everything would automagically work.

---

*Resurrected by Resurrection Bot 🧬*
