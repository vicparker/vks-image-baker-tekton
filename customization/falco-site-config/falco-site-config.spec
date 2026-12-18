Name:           falco-site-config
Version:        1.0.0
Release:        1%{?dist}
Summary:        Site configuration for Falco on VKS nodes
License:        Apache-2.0
BuildArch:      noarch
Source0:        10-after-containerd.conf
Requires:       falco = 0.45.2
# systemd owns the unit directories; the drop-in directory below is ours
BuildRequires:  systemd-rpm-macros

%description
Starts falco-modern-bpf.service after containerd.service, so the Falco container
plugin can connect to the containerd socket. Installs only a systemd drop-in and
changes no file owned by the falco package.

%prep
# nothing to unpack

%build
# nothing to build

%install
install -D -m 0644 %{SOURCE0} %{buildroot}%{_unitdir}/falco-modern-bpf.service.d/10-after-containerd.conf

%files
%dir %attr(0755,root,root) %{_unitdir}/falco-modern-bpf.service.d
%attr(0644,root,root) %{_unitdir}/falco-modern-bpf.service.d/10-after-containerd.conf

%changelog
* Tue Dec 08 2026 Platform Team <platform@example.com> - 1.0.0-1
- Initial package: order falco-modern-bpf.service after containerd.service
