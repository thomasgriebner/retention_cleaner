# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [1.2.1] - 2026-12-21

### Fixed
- Integration failed to load on Home Assistant 2026.11 and newer with `ImportError: cannot import name 'EntityCategory' from 'homeassistant.components.sensor'` (#39, #41). Thanks to PTST for the fix (#40).
- The coordinator now passes its config entry to Home Assistant explicitly, as current Home Assistant versions expect.

### Changed
- Minimum Home Assistant version is now 2024.11.0 (declared in `hacs.json`).
- CI tests against Python 3.12 and 3.14 and runs a weekly import check against the latest Home Assistant release, so breaking changes in Home Assistant show up before users hit them.

## [1.2.0] - 2026-02-03

### Added
- Runtime configuration entities for editing settings without restarting Home Assistant
  - **Number entities**: `retention_days`, `max_deletes`, `keep_minimum_files`, `max_files_in_folder`
  - **Switch entities**: `dry_run`, `remove_empty_folders`
  - **Text entities**: `pattern`, `only_extensions`, `except_extensions` (with input validation)
  - **Time entity**: `run_at` for changing daily cleanup schedule
  - **Sensor**: `base_path` (read-only, diagnostic)
  - Changes to number, text, and time entities trigger immediate scan to update file counts
  - Switch entity changes apply immediately without triggering scan

### Changed
- `dry_run` migrated from Select entity to Switch entity for better user experience
- Configuration values moved from sensor attributes to dedicated config entities
- Deleted bytes sensors now display in MB with 2 decimal places

### Fixed
- Number configuration entities now return integer values instead of float, preventing decimal separators (commas) in localized Home Assistant UIs

### Breaking Changes
- **Removed sensor attributes**: `base_path`, `pattern`, and `retention_days` no longer available as sensor extra_state_attributes
  - Migration: Use the new config entities instead (automatically created for all instances)
  - Existing automations or templates reading sensor attributes must be updated to use new entity IDs

## [1.1.1] - 2026-01-26

### Fixed
- Config flow validation error when configuring extension filters with default pattern value. Users can now set Only Extensions or Except Extensions without manually clearing the pattern field.

## [1.1.0]

### Added
- Support for `/share/` directory alongside `/media/` as allowed base path
  - Same security validation (symlink blocking, path traversal prevention) applies to both paths
  - UI strings and error messages updated to mention both allowed paths
  - German translations updated to reflect both allowed paths
- Extension filtering for selective cleanup (closes #15)
  - `only_extensions` option: Delete only specified file extensions (e.g., `.mp4,.jpg`)
  - `except_extensions` option: Delete all files except specified extensions (e.g., `.mkv,.log`)
  - Case-insensitive extension matching
  - Mutual exclusion validation: Use either file pattern OR extension filters
  - User-friendly comma-separated syntax for extensions
- Minimum file protection for retention safety
  - `keep_minimum_files` option: Always preserve N newest files (0-10,000)
  - Protects recent backups even with aggressive retention policies
  - Works seamlessly with all other filters (retention days, size, extensions, pattern)
  - Default: 0 (feature disabled)
- Maximum files limit per folder (closes #18)
  - `max_files_in_folder` option: Cap total number of files in directory (0-1,000,000)
  - Enforces file count limit after time-based cleanup
  - Deletes oldest files (by modification time) to reach target
  - Takes priority over `keep_minimum_files` setting
  - Respects `max_deletes` safety limit and `dry_run` mode
  - Default: 0 (feature disabled)
- Empty directory removal after cleanup
  - `remove_empty_folders` option: Remove empty subdirectories after file deletion
  - Runs bottom-up after all file cleanup operations complete
  - Preserves directories containing hidden files (e.g., `.gitkeep`, `.DS_Store`)
  - Never removes the configured `base_path` directory
  - Respects `dry_run` mode for safe testing
  - Gracefully handles race conditions and permission errors
  - Default: false (opt-in for safety)
- Folder size monitoring sensors for storage tracking
  - `total_folder_size_bytes` sensor: Shows total size of all files matching pattern/extension filters
  - `older_than_retention_size_bytes` sensor: Shows size of files eligible for deletion
  - Both sensors use DATA_SIZE device class for automatic unit conversion (KB/MB/GB)
  - Zero performance impact: Size calculated during existing file scan
  - Updates on every scan operation
  - Useful for comparing storage usage across multiple cleanup rules

### Changed
- Improved code quality with refactored helpers and reduced duplication
- Performance optimization: Cached extension set parsing

### Fixed
- Runtime safety checks to prevent misconfiguration with empty filters

## [1.0.10]

### Added
- State restoration support: Sensor values now persist across Home Assistant restarts
  - File count sensors retain their values (total files, older than retention, deleted last run)
  - Timestamp sensors maintain last scan and cleanup times
  - Performance metrics preserved (scan/cleanup duration)
  - Binary sensor state persists (path availability)

### Changed
- Test coverage improved to 90%+ with comprehensive state restoration testing
- All tests verified on Python 3.11 and 3.12

## [1.0.9]

### Fixed
- Use datetime objects with UTC timezone for TIMESTAMP device class sensors

## [1.0.8]

### Fixed
- (Reserved for already released version)

## [1.0.7]

### Fixed
- Remove invalid `configuration_url` from DeviceInfo (local paths not allowed)

## [1.0.6]

### Added
- Device name prefix to entity names for context-aware display
- `deleted_bytes_last_run` sensor with DATA_SIZE device class
- `last_scan_duration_ms` and `last_cleanup_duration_ms` performance sensors
- Pattern validation to block dangerous patterns (`*`, `**/*`)
- German translations for all new features

### Changed
- Icons updated to modern outline variants
- Type hints improved across all entity classes
- TIMESTAMP device class for `last_scan` and `last_cleanup` sensors

### Fixed
- Performance issue with double stat() calls (now single call per file)

## [1.0.5]

### Added
- Comprehensive debug logging throughout codebase
- Retry logic for transient file system errors (EAGAIN, EBUSY, EINTR)
- Specific exception types (disk full, read-only, permission errors)
- Docstrings for all coordinator methods

### Changed
- Improved error handling with automatic retries and exponential backoff

## [1.0.4]

### Added
- Distinctive icons for sensor entities
- Integration icons for Home Assistant UI

## [1.0.3]

### Fixed
- Hassfest manifest and config schema warnings

## [1.0.2]

### Changed
- Simplified entity names (device provides context)

## [1.0.1]

### Added
- Device registration for folder rules
- `last_scan` and `last_cleanup` timestamp sensors

## [1.0.0]

### Added
- Initial HACS release
- Rule-based file cleanup with retention policies
- Dry-run mode for safe testing
- Manual scan and cleanup buttons
- Binary sensor for path availability
- Daily scheduled cleanup
- Safety limits (max deletes, /media/ path restriction)
- Config flow for UI configuration
- Glob pattern support

[1.2.0]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.1.1...v1.2.0
[1.1.1]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.10...v1.1.0
[1.0.10]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.9...v1.0.10
[1.0.9]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.8...v1.0.9
[1.0.8]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.7...v1.0.8
[1.0.7]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.6...v1.0.7
[1.0.6]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.5...v1.0.6
[1.0.5]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.4...v1.0.5
[1.0.4]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.3...v1.0.4
[1.0.3]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.2...v1.0.3
[1.0.2]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/thomasgriebner/retention_cleaner/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/thomasgriebner/retention_cleaner/releases/tag/v1.0.0
