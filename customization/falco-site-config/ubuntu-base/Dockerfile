# Build context is the project root (see build.sh), so the shared kernel files can be copied in.
FROM ubuntu:24.04
# 1. apt-get wrapper: makes the Falco package install without building a kernel module
COPY falco-site-config/ubuntu-base/apt-get /usr/local/bin/apt-get
# 2. systemd drop-in: start falco-modern-bpf.service after containerd.service, so the Falco container plugin
#    can connect to the containerd socket. The base image becomes the node's root filesystem, so this lands on the node.
COPY falco-site-config/ubuntu-base/10-after-containerd.conf /usr/lib/systemd/system/falco-modern-bpf.service.d/10-after-containerd.conf
# 3. Kubernetes kernel tuning (sysctl and modules-load), the same two files the Photon and RHEL images get from the
#    vks-kernel-tuning RPM. Applied at boot by systemd-sysctl and systemd-modules-load.
COPY files/kernel-tuning/99-vks-kernel-tuning.conf /etc/sysctl.d/99-vks-kernel-tuning.conf
COPY files/kernel-tuning/99-vks-kernel-modules.conf /etc/modules-load.d/99-vks-kernel-modules.conf
# 4. Re-apply the sysctl file after /etc/sysctl.conf (systemd-sysctl reads that file last and the base image sets
#    fs.inotify.max_user_watches there). The template enables the service.
COPY files/kernel-tuning/vks-sysctl-apply.service /usr/lib/systemd/system/vks-sysctl-apply.service
RUN chmod 0755 /usr/local/bin/apt-get && chmod 0644 /usr/lib/systemd/system/falco-modern-bpf.service.d/10-after-containerd.conf \
    /etc/sysctl.d/99-vks-kernel-tuning.conf /etc/modules-load.d/99-vks-kernel-modules.conf /usr/lib/systemd/system/vks-sysctl-apply.service
