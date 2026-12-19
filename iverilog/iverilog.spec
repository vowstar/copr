%global pkgvers 0
%global scdate0 20261218
%global schash0 7daf88cf8f3d5f678d0b3979c93b3f8cf3356759
%global branch0 master
%global source0 https://github.com/steveicarus/iverilog.git

%global sshort0 %{expand:%%{lua:print(('%{schash0}'):sub(1,8))}}

Name:           iverilog
Version:        13.0
Release:        %{scdate0}.%{pkgvers}.git%{sshort0}%{?dist}
Summary:        Icarus Verilog is a verilog compiler and simulator
License:        GPLv2

URL:            http://iverilog.icarus.com

BuildRequires:  git gcc-c++ autoconf bison flex gperf
BuildRequires:  bzip2-devel readline-devel zlib-devel

%description
Icarus Verilog is a Verilog compiler that generates a variety of
engineering formats, including simulation. It strives to be true
to the IEEE-1364 standard.


%prep
%setup -T -c -n %{name}
git clone --depth 1 -n -b %{branch0} %{source0} .
git fetch --depth 1 origin %{schash0}
git reset --hard %{schash0}
git log --format=fuller


%build
%global optflags %(echo "%{optflags}" | sed 's|-Werror=format-security||')
chmod +x autoconf.sh
sh autoconf.sh
%configure
make %{?_smp_mflags}


%install
make    prefix=%{buildroot}%{_prefix} \
        bindir=%{buildroot}%{_bindir} \
        libdir=%{buildroot}%{_libdir} \
        libdir64=%{buildroot}%{_libdir} \
        includedir=%{buildroot}%{_includedir} \
        ivl_includedir=%{buildroot}%{_includedir}/iverilog \
        mandir=%{buildroot}%{_mandir}  \
        vpidir=%{buildroot}%{_libdir}/ivl/ \
        INSTALL="install -p" \
install


%files
%doc README.md
%doc examples/
%license COPYING
%{_bindir}/*
%{_libdir}/ivl
%{_mandir}/man1/*
# headers for PLI: This is intended to be used by the user.
%{_includedir}/iverilog/
# RHBZ 480531
%{_libdir}/*.a


%changelog
* Fri Dec 18 2026 vowstar <vowstar@gmail.com> - 13.0
- Update git pin to upstream 7daf88cf (PR 2081 scope-index signal lookup)

* Tue Sep 22 2026 Cristian Balint <cristian.balint@gmail.com> - 13.0
- Update git pin to upstream v13_0 (dfeee909)

* Sat Feb 06 2021 Cristian Balint <cristian.balint@gmail.com>
- upstream git builds

* Sun Feb 17 2019 Igor Gnatenko <ignatenkobrain@fedoraproject.org> - 10_2-5
- Rebuild for readline 8.0
