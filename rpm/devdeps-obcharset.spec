Name: devdeps-obcharset
Version: %(echo $VERSION)
Release: %(echo $RELEASE)%{?dist}
Summary: oceanbase charset tables
License: Commercial
AutoReqProv:no

%undefine _missing_build_ids_terminate_build
%define _build_id_links compat
# support debuginfo package, to reduce runtime package size
%define debug_package %{nil}
%define _prefix /usr/local/oceanbase/deps/devel

%description
oceanbase charset tables

%install
export PATH=${DEP_DIR}/bin:$PATH
export LIBRARY_PATH=${DEP_DIR}/lib:$LIBRARY_PATH
CPU_CORES=`grep -c ^processor /proc/cpuinfo`
ROOT_DIR=$OLDPWD/..

echo "ROOT_DIR: ${ROOT_DIR}"
cd ${ROOT_DIR}
bash build.sh clean
bash build.sh release
cd build_release
make -j ${CPU_CORES}

mkdir -p $RPM_BUILD_ROOT/%{_prefix}/lib/obcharset
mkdir -p $RPM_BUILD_ROOT/%{_prefix}/include/obcharset
cp ./lib/libcharset_tables.a $RPM_BUILD_ROOT/%{_prefix}/lib/obcharset/
cp ${ROOT_DIR}/lib/charset/*.h $RPM_BUILD_ROOT/%{_prefix}/include/obcharset

# package infomation
%files 
# set file attribute here
%defattr(-,root,root)
# need not list every file here, keep it as this
%{_prefix}
%exclude %dir %{_prefix}
%exclude %dir %{_prefix}/include
%exclude %dir %{_prefix}/lib64
 
%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig
 
%changelog
* Tue Oct 28 2025 huaixin.lmy
- version init
