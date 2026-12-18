Name:           vks-kernel-tuning
Version:        1.0.0
Release:        2%{?dist}
Summary:        Kubernetes kernel tuning for VKS nodes
License:        Apache-2.0
BuildArch:      noarch
# The two files are shared with the Ubuntu base image (files/kernel-tuning/ in the project); the Makefile copies them in
Source0:        99-vks-kernel-tuning.conf
Source1:        99-vks-kernel-modules.conf
Source2:        vks-sysctl-apply.service

%description
Installs a sysctl file (hugepages, inotify limits, somaxconn, vm.max_map_count)
and a modules-load file (ip_vs, nf_conntrack, wireguard) for Kubernetes nodes.
Also installs vks-sysctl-apply.service, which applies the sysctl file again
after /etc/sysctl.conf, because systemd-sysctl reads that file last and the
base images set fs.inotify.max_user_watches there.
Touches no kernel package, boot loader or kernel command line.

%prep
# nothing to unpack

%build
# nothing to build

%install
# /etc paths, the same as the Ubuntu base image, so the service can name one file on every OS
install -D -m 0644 %{SOURCE0} %{buildroot}%{_sysconfdir}/sysctl.d/99-vks-kernel-tuning.conf
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/modules-load.d/99-vks-kernel-modules.conf
install -D -m 0644 %{SOURCE2} %{buildroot}%{_unitdir}/vks-sysctl-apply.service

%files
%config(noreplace) %attr(0644,root,root) %{_sysconfdir}/sysctl.d/99-vks-kernel-tuning.conf
%config(noreplace) %attr(0644,root,root) %{_sysconfdir}/modules-load.d/99-vks-kernel-modules.conf
%attr(0644,root,root) %{_unitdir}/vks-sysctl-apply.service

%changelog
* Thu Dec 17 2026 Platform Team <platform@example.com> - 1.0.0-2
- Files now in /etc; add vks-sysctl-apply.service so fs.inotify.max_user_watches is not overridden by /etc/sysctl.conf

* Tue Dec 16 2026 Platform Team <platform@example.com> - 1.0.0-1
- Initial package: sysctl and modules-load files for Kubernetes nodes
