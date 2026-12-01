Name:		python-django-pgactivity
Version:	1.8.0
Release:	1
Summary:	Monitor, kill, and analyze Postgres queries.
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/AmbitionEng/django-pgactivity
Source0:	django_pgactivity-1.8.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(poetry-core)

%description
Monitor, kill, and analyze Postgres queries.

%prep
%setup -q -n django_pgactivity-1.8.0

%files
%license LICENSE
%doc README.md
%{python_sitelib}/django_pgactivity-1.8.0.dist-info
%{python_sitelib}/pgactivity
