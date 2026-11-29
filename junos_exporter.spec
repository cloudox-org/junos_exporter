%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: junos_exporter
Version: 0.17.5
Release: 1%{?dist}
Summary: Prometheus exporter for Junos device metrics
License: MIT
URL:     https://github.com/czerwonk/junos_exporter

Source0: https://github.com/czerwonk/junos_exporter/releases/download/v%{version}/prometheus-junos-exporter_%{version}_linux_amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default
Source4: %{name}.yaml

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for Junos device metrics.

%prep
%setup -q -D -c prometheus-junos-exporter_%{version}_linux_amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 640 %{SOURCE4} %{buildroot}%{_sysconfdir}/prometheus/%{name}.yaml


%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service
%config(noreplace) %attr(640, -, %{group})%{_sysconfdir}/prometheus/%{name}.yaml

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.17.5-1
- Update to 0.17.5
- Publish RPMs as GitHub release assets instead of copying them over SSH
- 0.17.5: Updated dependencies
- 0.17.4: Report per-collector scrape success as a metric #385
- 0.17.4: Expose exporter runtime and config reload metrics #390
- 0.17.4: Validate alarm filter at startup and default the connection expiry #394
- 0.17.3: Expose exporter build information as a metric #383
- 0.17.2: Binary is built with -trimpath and without debug symbols
- 0.17.1: Fix the -ssh.keyfile flag description
- 0.17.1/0.17.2: Container image changes (distroless, multi-arch); not relevant to the RPM
- 0.17.0: Add Security NAT collector for Juniper SRX #357
- 0.17.0: Prevent panics and data races during scrapes #380
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 0.16.2-1
- Bump to 0.16.2
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 0.16.1-1
- Initial packaging for the 0.16.1 branch
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 0.15.3-1
- Initial packaging for the 0.15.3 branch
