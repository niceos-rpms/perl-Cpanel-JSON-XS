# RU: Дополнительные тесты (xtest/author). Включаются явно сборщиком.
# EN: Extra tests (xtest/author). Enabled explicitly by the builder.
%bcond_with extra_tests

Name:           perl-Cpanel-JSON-XS
Version:        4.40
Release:        1%{?dist}
Summary:        Fast and correct JSON serializer (Cpanel JSON::XS)
Summary(ru):    Быстрый и корректный JSON сериализатор (Cpanel JSON::XS)

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Cpanel-JSON-XS
Source0:        https://cpan.metacpan.org/authors/id/R/RU/RURBAN/Cpanel-JSON-XS-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/perl-Cpanel-JSON-XS/raw/rawhide/f/Cpanel-JSON-XS-4.20-signature.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: XS-модуль — архитектурно-зависимый пакет (BuildArch не указываем).
# EN: XS module — architecture-dependent package (do not set BuildArch).

# RU: Избегаем мусорных provides/requires от документации и служебных сущностей.
# EN: Avoid noisy provides/requires from documentation and helper artifacts.
%{?perl_default_filter}

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(B)
BuildRequires:  perl(Carp)
BuildRequires:  perl(CBOR::XS)
BuildRequires:  perl(CPAN::Meta::YAML)
BuildRequires:  perl(Compress::LZF)
BuildRequires:  perl(Config)
BuildRequires:  perl(Convert::Bencode)
BuildRequires:  perl(Data::Dump)
BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(Devel::Peek)
BuildRequires:  perl(Encode) >= 1.9081
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(POSIX)
BuildRequires:  perl(Test)
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(Test::Simple)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(Tie::Array)
BuildRequires:  perl(Tie::Hash)
BuildRequires:  perl(XSLoader)
BuildRequires:  perl(YAML)
BuildRequires:  perl(YAML::Syck)
BuildRequires:  perl(YAML::XS)
BuildRequires:  perl(charnames)
BuildRequires:  perl(constant)
BuildRequires:  perl(lib)
BuildRequires:  perl(overload)
BuildRequires:  perl(strict)
BuildRequires:  perl(threads)
BuildRequires:  perl(threads::shared) >= 1.21
BuildRequires:  perl(utf8)
BuildRequires:  perl(warnings)
BuildRequires:  perl-devel

%if %{with extra_tests}
BuildRequires:  perl(Class::XSAccessor)
BuildRequires:  perl(Hash::Util)
BuildRequires:  perl(JSON) >= 2.09
BuildRequires:  perl(JSON::PP) >= 2.09
BuildRequires:  perl(JSON::XS)
BuildRequires:  perl(List::MoreUtils)
BuildRequires:  perl(Math::BigFloat) >= 1.16
BuildRequires:  perl(Math::BigInt)
BuildRequires:  perl(Perl::MinimumVersion) >= 1.20
BuildRequires:  perl(Pod::Spell::CommonMistakes)
BuildRequires:  perl(Test::CPAN::Changes)
BuildRequires:  perl(Test::CPAN::Meta) >= 0.12
BuildRequires:  perl(Test::CheckChanges)
BuildRequires:  perl(Test::Kwalitee)
BuildRequires:  perl(Test::LeakTrace)
BuildRequires:  perl(Test::MinimumVersion) >= 0.008
BuildRequires:  perl(Test::Pod) >= 1.00
BuildRequires:  perl(Test::Pod::Coverage) >= 1.04
BuildRequires:  perl(Text::CSV_XS)
BuildRequires:  perl(Tie::IxHash)
BuildRequires:  perl(Time::Piece)
BuildRequires:  perl(common::sense) >= 3.5
%endif

Requires:       perl(Carp)
Requires:       perl(Scalar::Util)
Requires:       perl(overload)

Recommends:     perl(Math::BigFloat) >= 1.16
Recommends:     perl(Math::BigInt)

Suggests:       perl(Bencode)
Suggests:       perl(CBOR::XS)
Suggests:       perl(CPAN::Meta::YAML)
Suggests:       perl(Compress::LZF)
Suggests:       perl(Data::Dump)
Suggests:       perl(Data::Dumper)
Suggests:       perl(Sereal::Decoder)
Suggests:       perl(Sereal::Encoder)
Suggests:       perl(YAML)
Suggests:       perl(YAML::Syck)
Suggests:       perl(YAML::XS)

%description
Converts Perl data structures to JSON and vice versa. Primary goal is
correctness, secondary goal is speed (implemented in C/XS).

%description -l ru
Модуль преобразует структуры данных Perl в JSON и обратно. Главная цель —
корректность, вторая — скорость. Для скорости реализован на C (XS).

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%prep
%setup -q -n Cpanel-JSON-XS-%{version}

# RU: Исправляем нестандартные shebang в примерах.
# EN: Fix non-standard shebangs in examples.
%{__perl} -pi -e 's|^#!/opt/bin/perl|#!/usr/bin/perl|' eg/*

# RU: Отключаем проверку подписи (иные режимы проверки не нужны при патчах/правках).
# EN: Disable signature checks (not relevant when patching/modifying sources).
%patch -P 0

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1 \
    OPTIMIZE="%{optflags}"

%make_build

%install
%{__rm} -rf %{buildroot}

%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%if %{with extra_tests}
# RU: Расширенные тесты (xtest) и author-тестирование включаем только при явном запросе.
# EN: Run extended (xtest) and author tests only when explicitly requested.
%{__make} test xtest AUTHOR_TESTING=1
%else
%{__make} test
%endif

%files -f %{name}.files
%license COPYING
%doc Changes README eg/
%{_bindir}/cpanel_json_xs



%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 4.40-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
