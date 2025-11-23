Name:           meta-tauri-devel
Version:        1.0
Release:        1%{?dist}
Summary:        Meta-package for Tauri development dependencies

License:        MIT
BuildArch:      noarch

Requires:       webkit2gtk4.1-devel
Requires:       openssl-devel
Requires:       curl
Requires:       wget
Requires:       file
Requires:       libappindicator-gtk3-devel
Requires:       librsvg2-devel
Requires:       libxdo-devel
Requires:       gcc
Requires:       gcc-c++
Requires:       make
Requires:       flatpak-builder

%description
This meta-package installs all non-Rust development dependencies required
for building Tauri applications.

%prep
%build
%install
%files

%changelog
* Sun Nov 23 2025 Mart Roosmaa <mart@roosmaa.net> 1.0-1
- Add meta-tauri-devel package


