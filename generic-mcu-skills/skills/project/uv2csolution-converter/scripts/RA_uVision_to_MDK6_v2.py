#!/usr/bin/env python3
#
############################################################
# Python script to fixup following files after an import of
# a RASC generated Renesas RA MCU uVision project by MDKv6
############################################################
# AWB : 2026-06-24 : Initial version
#       2026-07-09 : Added "hex output" to cproject.yml
#       2026-12-01 : Check inputs before any change, safe to run again,
#                    target type from the csolution, exit code on error
############################################################
#
# Usage: RA_uVision_to_MDK6_v2.py [<project directory> [<target type>]]
#
# The project directory defaults to the current directory. The target type
# defaults to the only target type of the *.csolution.yml in the project
# directory or its parent directory.

import sys
import os
import re
import glob
import shutil
import datetime


def fail(message):
  print('*** Error ' + os.path.basename(sys.argv[0]) + ': ' + message)
  sys.exit(1)


def target_types(csolution_file):
  # Names of the target types of a csolution file, read without a YAML library
  names = []
  in_target_types = False
  with open(csolution_file, 'r') as file:
    for line in file:
      if re.match(r'^\s*target-types:\s*$', line):
        in_target_types = True
        indent = len(line) - len(line.lstrip())
        continue
      if in_target_types:
        if line.strip() and not line.lstrip().startswith('#') and len(line) - len(line.lstrip()) <= indent:
          break
        match = re.match(r'^\s*-\s*type:\s*["\']?([^"\'#\s]+)', line)
        if match:
          names.append(match.group(1))
  return names


#############################################################
# Read command line arguments
#############################################################

if len(sys.argv) > 3:
  fail('incorrect arguments. Usage: ' + os.path.basename(sys.argv[0]) + ' [<project directory> [<target type>]]')

projdir = sys.argv[1] if len(sys.argv) >= 2 else '.'
target = sys.argv[2] if len(sys.argv) == 3 else None

realpath = os.path.abspath(projdir)
actualproj = os.path.basename(realpath)

cprojectyml_file = os.path.join(realpath, actualproj + '.cproject.yml')
linkscript_file = os.path.join(realpath, 'script', 'fsp.scat')

#############################################################
# Check all inputs before any file is changed
#############################################################

for required in (cprojectyml_file, linkscript_file):
  if not os.path.isfile(required):
    fail('file not found: ' + required + '. No file was changed.')

if target is None:
  csolutions = sorted(glob.glob(os.path.join(realpath, '*.csolution.yml')) +
                      glob.glob(os.path.join(os.path.dirname(realpath), '*.csolution.yml')))
  if len(csolutions) != 1:
    fail('found ' + str(len(csolutions)) + ' *.csolution.yml files; give the target type as the second argument. No file was changed.')
  names = target_types(csolutions[0])
  if len(names) != 1:
    fail(csolutions[0] + ' has the target types ' + str(names) + '; give the target type as the second argument. No file was changed.')
  target = names[0]

print('\n=================================')
print('= RASC project fix up for MDKv6 =')
print('=================================')
print('  Target type: ' + target)
postfix = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')

#############################################################
# cproject.yml
#############################################################

print("\n# Updating project's 'cproject.yml' file ...")
print('  ' + cprojectyml_file)

# Take a backup first, just in case
shutil.copy(cprojectyml_file, cprojectyml_file + '.' + postfix)

with open(cprojectyml_file, 'r') as file:
  filecontent = file.read()

print('## Fixing up via file references')
filecontent = filecontent.replace("@./via/rasc_armclang.via", "@$ProjectDir()$/via/rasc_armclang.via")
filecontent = filecontent.replace("./via/rasc_armasm.via", '$ProjectDir()$/via/rasc_armasm.via')
filecontent = filecontent.replace("./via/rasc_armlink.via", "$ProjectDir()$/via/rasc_armlink.via")

if not filecontent.endswith('\n'):
  filecontent += '\n'

if re.search(r'^  generators:', filecontent, re.MULTILINE):
  print('## Generator: already in the project, not changed')
else:
  print('## Adding generator')
  filecontent += ('  generators:\n'
                  '    base-dir: $ProjectDir()$\n'
                  '    options:\n'
                  '    - generator: Renesas RA Smart Configurator\n'
                  '      path: ./\n')

if re.search(r'^  output:', filecontent, re.MULTILINE):
  print('## Output: already in the project, not changed')
else:
  print('## Adding Hex file output (for AC6 GDB issue)')
  # See https://open-cmsis-pack.github.io/cmsis-toolbox/Troubleshooting/#generate-hex-file
  filecontent += ('  output:\n'
                  '    type:\n'
                  '      - elf\n'
                  '      - hex     # create HEX file to bypass GDB loader problem with AC6\n'
                  '      - map     # create MAP file (optional)\n')

with open(cprojectyml_file, 'w') as file:
  file.write(filecontent)

#############################################################
# Linker script
#############################################################

print("\n# Updating project's linker scripts ...")
print('  Main linker script : ' + linkscript_file)
print('## Fixing up paths to linker sub-scripts')

# Take a backup first, just in case
shutil.copy(linkscript_file, linkscript_file + '.' + postfix)

with open(linkscript_file, 'r') as file:
  filecontent = file.read()

# Add "../" only where it is not there yet, so that a second run changes nothing
filecontent = re.sub(r'(?<!\.\./)\bmemory_regions\.scat', '../memory_regions.scat', filecontent)
filecontent = re.sub(r'(?<!\.\./)\bfsp_gen\.scat', '../fsp_gen.scat', filecontent)

with open(linkscript_file, 'w') as file:
  file.write(filecontent)

#############################################################
# Pre- and post-build batch files (run by the build: no "pause")
#############################################################

print('\n# Creating post-build batch file...')
postbuild_file = os.path.join(realpath, 'postbuild.bat')
print('  ' + postbuild_file)
string = 'call rasc_launcher.bat "rasc_version.txt" -nosplash --launcher.suppressErrors '
string = string + '--gensmartbundle --compiler ARMv6 --devicefamily ra "configuration.xml" '
string = string + '"./out/' + actualproj + '/' + target + '/' + actualproj + '.axf" 2> "%TEMP%/rasc_stderr.out"'

with open(postbuild_file, 'w') as file:
  file.write(string + '\n')

print('\n# Creating pre-build batch file...')
prebuild_file = os.path.join(realpath, 'prebuild.bat')
print('  ' + prebuild_file)
string = 'call rasc_launcher.bat "rasc_version.txt" -nosplash --launcher.suppressErrors --generate --compiler ARMv6 --devicefamily ra "configuration.xml" 2> "%TEMP%\\rasc_stderr.out" && echo. > "output.rasc"'

with open(prebuild_file, 'w') as file:
  file.write(string + '\n')

print('\n*** Finished! ***')
sys.exit(0)
