# Runtime freshness and ownership

Before accepting runtime evidence, identify the process and artifact actually under test: PID/port or device instance, repository/build source, launch command, mode, and a unique build marker, served symbol, version, or output that ties it to the intended change. File mtimes or a successful build alone are not that link.

Inspect the project's launch/help output. Test/watch/reload behavior can change in CI or production mode. When hot reload is unavailable, explicitly rebuild/restart the owned instance and verify the new artifact before recapturing evidence. Use readiness polling with a deadline and a meaningful state, not an arbitrary sleep alone.

Before launching, check whether the desired resource is already in use. Reuse or coordinate with its owner where permitted. Record only the PID/process group, port, temporary paths, and device sessions this task owns. Preserve logs/captures before cleanup; terminate only owned resources. A broad kill by tool name or cleanup of another task's work is not justified.

If the target runtime cannot be made fresh or reached, stop that acceptance gate and report the exact mismatch. Continue independent static/fixture work, clearly labeled.
