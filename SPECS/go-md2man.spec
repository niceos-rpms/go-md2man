%define gopath_comp github.com/cpuguy83/go-md2man

Name:           go-md2man
Version:        2.0.7
Release:        1%{?dist}
Summary:        Convert Markdown to roff using Go
Summary(ru):    Преобразование Markdown в roff с использованием Go
License:        MIT
URL:            https://github.com/cpuguy83/go-md2man
Source0:        %{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  go >= 1.11
BuildRequires:  which

%description
go-md2man is a utility for converting Markdown documents into roff, a format used for generating Unix manual pages.
It helps convert Markdown-written documentation into a form suitable for installation as man pages.

%description -l ru
go-md2man — утилита для преобразования Markdown-документов в формат roff, используемый для создания man-страниц. Она
помогает конвертировать документацию, написанную в Markdown, в формат, подходящий для системной документации
Unix-подобных операционных систем.

%prep
%autosetup

cd ../
mkdir -p "$(dirname "src/%{gopath_comp}")"
mkdir -p src/%{gopath_comp}
mv %{name}-%{version}/* src/%{gopath_comp}/
mv src %{name}-%{version}/

%build
export GOPATH="$(pwd)"
cd src/%{gopath_comp}

export GO111MODULE=on
export GOPROXY=https://proxy.golang.org,direct
make %{?_smp_mflags} GO111MODULE=on

%install
cd src/%{gopath_comp}
install -v -m 0755 -D -t %{buildroot}%{_bindir} bin/go-md2man
install -v -m 0644 -D -t %{buildroot}%{_docdir}/licenses/%{name} LICENSE.md

%files
%defattr(-,root,root)
%{_bindir}/go-md2man
%{_docdir}/licenses/%{name}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2.0.7-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
