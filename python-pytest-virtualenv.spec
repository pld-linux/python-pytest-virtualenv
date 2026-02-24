#
# Conditional build:
%bcond_without	tests	# unit/integration tests

Summary:	Py.test Virtualenv Fixture
Summary(pl.UTF-8):	Osprzęt virtualenv dla modułu Py.test
Name:		python-pytest-virtualenv
# keep 1.7.x here for python2 support
Version:	1.7.0
Release:	0.1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/pytest-virtualenv/
Source0:	https://files.pythonhosted.org/packages/source/p/pytest-virtualenv/pytest-virtualenv-%{version}.tar.gz
# Source0-md5:	6e5edf102ef8bb00c902a4ea15be83ae
URL:		https://github.com/manahl/pytest-plugins
BuildRequires:	python-modules >= 1:2.7
BuildRequires:	python-setuptools
BuildRequires:	python-setuptools_git
%if %{with tests}
BuildRequires:	python-mock
BuildRequires:	python-pytest
BuildRequires:	python-pytest-fixture-config
BuildRequires:	python-pytest-shutil
BuildRequires:	python-virtualenv
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python-modules >= 1:2.7
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Create a Python virtual environment in your test that cleans up on
teardown. The fixture has utility methods to install packages and list
what's installed.

%description -l pl.UTF-8
Tworzenie w teście środowiska wirtualnego, które czyści się przy
rozbiórce (teardown). Osprzęt ma metody narzędziowe do instalowania i
listowania zainstalowanych pakietów.

%prep
%setup -q -n pytest-virtualenv-%{version}

%build
%py_build

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python} -m pytest tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py_install

%py_postclean

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.md LICENSE README.md
%{py_sitescriptdir}/pytest_virtualenv.py[co]
%{py_sitescriptdir}/pytest_virtualenv-%{version}-py*.egg-info
