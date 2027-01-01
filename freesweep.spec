Name:           freesweep
Version:        1.0.2
Release:        3%{?dist}
Summary:        Console minesweeper-style game using curses

License:        GPL-2.0-or-later
URL:            https://github.com/rwestlund/freesweep
Source0:        %{url}/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz
# Fix C23/GCC 16 compatibility (already fixed in upstream master)
Patch0:         freesweep-modern-c.patch
# Do not overwrite a best time with a slower one (already fixed in upstream master)
Patch1:         freesweep-keep-best-time.patch

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  ncurses-devel
BuildRequires:  pkgconf-pkg-config

%description
Freesweep is a console minesweeper-style game written in C for Unix-like
systems. The ncurses library is preferred, but standard System V curses will
work almost perfectly. Features include boards up to 1024x1024, saving and
loading of boards, a personal "best times" file, and color.

%prep
%autosetup -n %{name}-%{version} -p1

%build
# The game reads its global configuration from prefsdir, not sysconfdir
%configure --with-prefsdir=%{_sysconfdir}
# Upstream did not bump VERSION in Makefile.in for the 1.0.2 release
%make_build VERSION=%{version}

%install
mkdir -p \
    %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir} \
    %{buildroot}%{_mandir}/man6
install -p -m 0755 freesweep %{buildroot}%{_bindir}/freesweep
install -p -m 0644 sweeprc %{buildroot}%{_sysconfdir}/sweeprc
install -p -m 0644 freesweep.6 %{buildroot}%{_mandir}/man6/freesweep.6

%files
%license COPYING
%doc README.md
%{_bindir}/freesweep
%config(noreplace) %{_sysconfdir}/sweeprc
%{_mandir}/man6/freesweep.6*

%changelog
* Wed Dec 30 2026 Yusuf Evran <yusuf@evran.tr> - 1.0.2-2
- Read the global configuration from /etc/sweeprc
- Do not overwrite a best time with a slower one
- Report the correct version in freesweep -v

* Wed Dec 30 2026 Yusuf Evran <yusuf@evran.tr> - 1.0.2-1
- Initial Fedora package based on upstream v1.0.2 release
- Patch PrintGPL() call and signal handler pointer casts for modern GCC

* Fri Jan 01 2027 Yusuf Evran <yusuf@evran.tr> - 1.0.2-3
- Simplify the C23 patch: drop redundant casts and config.h.in changes
