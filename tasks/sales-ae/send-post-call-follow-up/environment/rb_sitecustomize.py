"""Installed as sitecustomize.py in RevenueBench images (task environments and the llm_eval sandbox).

The task clock uses libfaketime with an absolute start time (FAKETIME="@..."), which makes Python's
time.sleep() fail with OSError [Errno 22] (it sleeps via clock_nanosleep on an absolute deadline).
That broke DjangoCRM's mass-mail thread (a traceback on every crm-cli call) and any agent script that
sleeps. select() with a relative timeout is unaffected, so fall back to it.

Canonical copy: tools/llm_judge/rb_sitecustomize.py (`validate_llm_judge_tasks.py --sync` installs it).
"""
import select as _select
import time as _time

_original_sleep = _time.sleep


def _sleep(seconds):
    try:
        _original_sleep(seconds)
    except OSError:
        if seconds and seconds > 0:
            _select.select([], [], [], seconds)


_time.sleep = _sleep
