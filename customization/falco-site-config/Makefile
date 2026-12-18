# make rpm   build falco-site-config and vks-kernel-tuning in a ubi9 container -> out/RPMS/noarch/*.rpm, rpmlint output
#            (vks-kernel-tuning takes its two files from ../files/kernel-tuning, shared with the Ubuntu base image)
# make repo  make a dnf repo (repodata) from the RPM               -> out/repo/
# createrepo_c is not in UBI, so `repo` runs in a CentOS Stream 9 container.
UBI    ?= registry.access.redhat.com/ubi9/ubi
STREAM ?= quay.io/centos/centos:stream9
OUT    ?= $(CURDIR)/out
ROOT   ?= $(abspath $(CURDIR)/..)

rpm:
	mkdir -p $(OUT)
	docker run --rm --platform linux/amd64 -v $(ROOT):/proj:ro -v $(OUT):/out $(UBI) bash -euxc '\
	  dnf -y install rpm-build rpmlint systemd-rpm-macros >/dev/null; \
	  mkdir -p /root/rpmbuild/SOURCES && cp /proj/falco-site-config/src/* /proj/files/kernel-tuning/* /root/rpmbuild/SOURCES/; \
	  rpmbuild -bb /proj/falco-site-config/falco-site-config.spec; \
	  rpmbuild -bb /proj/falco-site-config/vks-kernel-tuning.spec; \
	  rm -rf /out/RPMS; cp -r /root/rpmbuild/RPMS /out/RPMS; \
	  rpmlint /out/RPMS/noarch/*.rpm || true'

repo: rpm
	docker run --rm --platform linux/amd64 -v $(OUT):/out $(STREAM) bash -euxc '\
	  dnf -y --enablerepo=crb install createrepo_c >/dev/null; \
	  rm -rf /out/repo; mkdir -p /out/repo; cp /out/RPMS/noarch/*.rpm /out/repo/; createrepo_c /out/repo'

# TODO: signing. No key or process was provided. To sign: rpmsign --addsign out/repo/*.rpm, then run createrepo_c again,
# set gpgcheck and a gpgkey on the repo. The Image Baker repomds entry has no gpgKey field, so the baker writes gpgcheck=0.
