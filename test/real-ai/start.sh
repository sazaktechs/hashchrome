#!/bin/bash
# A separate Chrome that may use its own AI also on a weak computer (needs 20 GB of free disk space and Chrome 160 or similar).
# Then: python on.py (turns the setting on), click "Set it up for free" or call LanguageModel.create once, python quality.py
export DIR=${DIR:-/tmp/hashchrome-ai}; mkdir -p "$DIR"
exec google-chrome --user-data-dir="$DIR/ai-profile" --remote-debugging-port=9333 --no-first-run --no-default-browser-check \
  '--enable-features=OptimizationGuideOnDeviceModel:compatible_on_device_performance_classes/*,OnDeviceModelCpuBackend:on_device_cpu_processor_count_threshold/1/on_device_cpu_ram_threshold_mb/2000' about:blank
