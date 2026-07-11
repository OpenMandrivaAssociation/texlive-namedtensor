%global tl_name namedtensor
%global tl_revision 65346

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.4
Release:	%{tl_revision}.1
Summary:	Macros for named tensor notation
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/namedtensor
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/namedtensor.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/namedtensor.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This style file provides macros for named tensor notation. Please see
the paper 'Named Tensor Notation' for background on this notation.

