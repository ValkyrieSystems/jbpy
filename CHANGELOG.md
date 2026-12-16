# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- TRE support: SECURA
- `core.dlvl_ccs_origins` function

### Changed
- Minimum required Python is now 3.13

### Fixed
- Typo in `jbpy.extensions.tre.ICHIPB`: "XFRM_FLG" -> "XFRM_FLAG"
- CLEVEL computation failure when ALVLs referenced later DLVLs


## [0.7.0] - 2026-11-13

### Added
- Functions for reading and writing uncompressed image data

### Removed
- Some image_data helper functions


## [0.6.1] - 2026-06-15

### Fixed
- `SubFile.seek` for some integer-like scalar types (e.g. `numpy.unsignedinteger`)


## [0.6.0] - 2026-02-03

### Added
- `print()` method now supports the `file` argument
- `as_json()` and `as_text()` methods

### Fixed
- `SubFile` methods `readinto`, `readline`, and `readlines` now terminate at the end of the subfile


## [0.5.1] - 2025-12-17

### Fixed
- `jbpy.core.DataExtensionSegment.load()` for DES subheaders with conditional, user-defined fields


## [0.5.0] - 2025-12-16 [YANKED]

### Added
- Support for Python 3.14
- Support for DES subheader plugins
- `available_des_subheaders` function to `jbpy` namespace
- Ability to parse TRE-OVERFLOW DES
- `readable` method to `SubFile`

### Changed
- Recognized DES user-defined subheader fields are no longer subfields of `DESSHF`
- `XmlDataContentSubheader` moved from `jbpy.core` to `jbpy.extensions.des_subheader`
- `jbpy.core.DESSHF_Factory` replaced by `jbpy.core.des_subheader_factory`

### Fixed
- Typo in `jbpy.core.TextSubheader` field `TXTFMT` range check: UTI -> UT1


## [0.4.0] - 2025-11-05

### Added
- Encoded range checking to `core.Field`
- TRE support: BLOCKA, EXOPTA, GEOPSB, ICHIPB, J2KLRA, PRJPSB, REGPTB, RPC00B, STDIDC, USE00A
- `FloatFormat` converter
- `FlexibleFloat` converter
- `sign` parameter to `core.Integer`
- `core.AllOf` range check

### Changed
- `core.Field`s can be nullable (e.g. space-filled)
- Setting `core.Field.encoded_value` truncates to the field's size
- `core.Field` constructor takes a converter instance instead of class
- `core.PythonConverter.to_bytes` requires a minimum `size` argument and no longer truncates
- Segments are initialized to a minimum data size
- Modified `core.Field.__init__`; some args are now keyword-only and/or optional

### Fixed
- Minutes pattern no longer overwrites months pattern in `DATETIME_REGEX`
- Prevent spurious warnings about TRE names shorter than 6 characters


## [0.3.0] - 2025-10-16

### Added
- `readinto`, `readline`, and `readlines` methods to `SubFile`
- `py.typed` marker file
- `examples` subpackage demonstrating how jbpy can be used
- `image_data` submodule containing functions to aid parsing image segment data

### Changed
- `AnyOf` now short-circuits

### Removed
- Unnecessary LSSHn and LTSHn callbacks
- MIL-STD-2500C based `ICAT` enumeration. JBP uses the NTB Field Value Registry.

### Fixed
- Only add `DESSHF` to `DataExtensionSubheader` when `DESSHL` is nonzero


## [0.2.0] - 2025-08-26

### Added
- Support for Text and Graphic subheaders
- `SubFile` class and `as_filelike` method to improve compatibility with other libraries
- `jbpdump` utility for pulling the content out of segments
- `jbpinfo` now supports formatting the output as JSON
- CLI utilities now use `smart_open` if it is installed

### Fixed
- Handling for broken pipes when output of CLI utility is piped to another command


## [0.1.0] - 2025-05-26

### Added
- Basic JBP functionality copied from SARkit's `_nitf_io.py`
- TRE support: SECTGA

[unreleased]: https://github.com/ValkyrieSystems/jbpy/compare/v0.7.0...HEAD
[0.7.0]: https://github.com/ValkyrieSystems/jbpy/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/ValkyrieSystems/jbpy/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/ValkyrieSystems/jbpy/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/ValkyrieSystems/jbpy/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/ValkyrieSystems/jbpy/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/ValkyrieSystems/jbpy/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/ValkyrieSystems/jbpy/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/ValkyrieSystems/jbpy/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/ValkyrieSystems/jbpy/releases/tag/v0.1.0
