Name:           python3-pyrsistent
Version:        0.20.0
Release:        1%{?dist}
Summary:        Persistent/Functional/Immutable data structures
Summary(ru):    Персистентные (неизменяемые) функциональные структуры данных

License:        MIT AND BSD-3-Clause
URL:            https://pypi.org/project/pyrsistent
Source0:        https://files.pythonhosted.org/packages/ce/3a/5031723c09068e9c8c2f0bc25c3a9245f2b1d1aea8396c787a408f2b95ca/pyrsistent-0.20.0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  python3-attrs
BuildRequires:  python3-devel
BuildRequires:  python3-hypothesis
BuildRequires:  python3-libs
BuildRequires:  python3-setuptools
BuildRequires:  python3-six
BuildRequires:  python3-sortedcontainers
BuildRequires:  python3-xml

Requires:       python3
Requires:       python3-attrs
Requires:       python3-libs

%description
Pyrsistent provides a collection of persistent (immutable) data structures for
Python. Operations that would normally mutate a collection instead return a new
version with the requested change, leaving the original object unchanged. This
helps avoid hidden side effects and supports a more functional programming
style.

%description -l ru
Pyrsistent — набор персистентных коллекций (функциональных структур данных).
Персистентность в данном контексте означает неизменяемость: однажды созданная
структура данных не меняется.

Любой метод, который в обычной коллекции изменил бы содержимое, в Pyrsistent
возвращает новую версию структуры с внесёнными изменениями, оставляя исходный
объект нетронутым. Такой подход помогает избегать «скрытых» побочных эффектов и
упрощает понимание поведения программы.

Pyrsistent вдохновлён персистентными структурами данных из стандартной
библиотеки Clojure и использует разделение общих частей за счёт копирования
только необходимых путей (path copying), сохраняя при этом «питоничный» API.

%prep
%autosetup -n pyrsistent-%{version}

%build
%py3_build

%install
%py3_install

%check
python3 setup.py test

%files
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 0.20.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
