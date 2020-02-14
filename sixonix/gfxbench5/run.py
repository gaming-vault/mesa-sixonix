#!/usr/bin/env python3
"""runs the gfxbench benchmark"""

import os
import os.path as path
import glob
import json
import sixonix
import shutil
import sys

from .. import config

def run(test, args, env):
    """test gfxbench"""
    conf = config.get_config_for_module('gfxbench5')
    assert len(conf.executables) == 1
    executable_path = path.join(conf.benchmark_path, conf.executables[0])

    base_dir = path.join(path.dirname(executable_path), '..')
    results_dir = os.path.join(base_dir, 'results')
    tests = {
        'aztec_ruins_gl_high': 'gl_5_high',
        'aztec_ruins_gl_normal': 'gl_5_normal',
        'aztec_ruins_gl_high_o': 'gl_5_high_off',
        'aztec_ruins_gl_normal_o': 'gl_5_normal_off',
        'aztec_ruins_vk_high': 'vulkan_5_high',
        'aztec_ruins_vk_normal': 'vulkan_5_normal',
        'aztec_ruins_vk_high_o': 'vulkan_5_high_off',
        'aztec_ruins_vk_normal_o': 'vulkan_5_normal_off',
        'manhattan': 'gl_manhattan31',
        'manhattan_o': 'gl_manhattan31_off',
        'manhattan30': 'gl_manhattan',
        'manhattan30_o': 'gl_manhattan_off',
        'car_chase': 'gl_4',
        'car_chase_o': 'gl_4_off',
        'trex': 'gl_trex',
        'trex_o': 'gl_trex_off',
        'fill': ' gl_fill2',
        'fill_o': ' gl_fill2_off',
        'tess': 'gl_tess',
        'tess_o': 'gl_tess_off',
        'alu2': 'gl_alu2',
        'alu2_o': 'gl_alu2_off',
        'driver2': 'gl_driver2',
        'driver2_o': 'gl_driver2_off',
        'egypt': 'gl_egypt',
        'egypt_o': 'gl_egypt_off',
    }

    if os.path.exists(results_dir):
        shutil.rmtree(results_dir)

    cmd = [executable_path,
           '-b', base_dir,
           '-t', tests[test],
    ]
    if tests[test].startswith('vulkan'):
        cmd += ['--gfx', 'vulkan']
    else:
        cmd += ['--gfx', 'glfw']

    cmd += ['--ei', '-offscreen_width=' + str(args.width),
            '--ei', '-offscreen_height=' + str(args.height)]
    if args.fullscreen:
        cmd += ['--ei', '-fullscreen=1']
    else:
        cmd += ['-w', str(args.width), '-h', str(args.height)]

    sixonix.exec(args, cmd, env=env)

    result = glob.glob(results_dir + '/*/*.json')
    assert len(result) == 1
    score = json.load(open(result[0]))
    fps = float(score['results'][0]['gfx_result']['fps'])

    shutil.rmtree(results_dir)

    return fps
