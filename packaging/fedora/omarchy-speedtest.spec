Name:           omarchy-speedtest
Version:        0.2.4
Release:        1%{?dist}
Summary:        Command-line network speed test for Omarchy
License:        MIT
URL:            https://github.com/omacom/omarchy-speedtest
Source0:        %{url}/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz

ExclusiveArch:  x86_64 aarch64
BuildRequires:  golang >= 1.27.0
Requires:       ca-certificates

%description
Measure download or upload speed against speed.omarchy.org. The client
reports progress and the final rate in Mbps, or a single result in JSON.

%prep
%autosetup

%build
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
go build -trimpath -buildvcs=false -ldflags='-B gobuildid -X main.version=%{version}' -o %{name} .

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%check
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
go test ./...
test "$(%{buildroot}%{_bindir}/%{name} --version)" = '%{name} %{version}'

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
