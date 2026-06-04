#!/usr/bin/env python3
#
# Simple VXI-11 commandline interface
#
# Copyright (c) 2014-2017 Michael Walle
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
#
# Description:
# Commands are sent to the VXI-11 device after every newline. If the command
# ends in '?' the response is received.
#

import argparse
import time
import sys
import logging
import readline

from . import __version__
from .vxi11 import Instrument, Vxi11Exception

LOCAL_COMMANDS = {
        '%SLEEP': (1, 1, lambda a: time.sleep(float(a[0])/1000)),
}

def process_local_command(cmd):
    args = cmd.split()
    if args[0] in LOCAL_COMMANDS:
        cmd_info = LOCAL_COMMANDS[args[0]]
        if cmd_info[0] <= len(args[1:]) <= cmd_info[1]:
            cmd_info[2](args[1:])
        else:
            print('Invalid number of arguments for command %s' % args[0])
    else:
        print('Unknown command "%s"' % cmd)

def main():
    parser = argparse.ArgumentParser(
            usage='%(prog)s [options] <host> [<name>]')
    parser.add_argument('-d', action='store_true', dest='debug',
            help='enable debug messages')
    parser.add_argument('-v', action='store_true', dest='verbose',
            help='be more verbose')
    parser.add_argument('-V', action='store_true', dest='version',
            help='show version')
    parser.add_argument('--always-check-esr', action='store_true',
            dest='check_esr',
            help='Check the error status register after every command')
    parser.add_argument('args', nargs='*', metavar='host')

    options = parser.parse_args()
    args = options.args

    if options.version:
        print('vxi11-cli v%s' % (__version__,))
        sys.exit(0)

    logging.basicConfig()
    if options.verbose:
        logging.getLogger('vxi11').setLevel(logging.INFO)
    if options.debug:
        logging.getLogger('vxi11').setLevel(logging.DEBUG)

    if len(args) < 1:
        print(parser.format_help())
        sys.exit(1)

    host = args[0]
    name = None
    if len(args) > 1:
        name = args[1]

    v = Instrument(host, name)
    v.open()

    print("Enter command to send. Quit with 'q'. Read with '?'.")
    try:
        while True:
            cmd = input('=> ')
            if cmd == 'q':
                break
            if cmd.startswith('%'):
                process_local_command(cmd)
                continue
            if len(cmd) > 0:
                is_query = cmd.split(' ')[0][-1] == '?'
                try:
                    if is_query:
                        if len(cmd) > 1:
                            v.write(cmd)
                        print(v.read())
                    else:
                        v.write(cmd)
                    if options.check_esr:
                        esr = int(v.ask('*ESR?').strip())
                        if esr != 0:
                            print('Warning: ESR was %d' % esr)
                except Vxi11Exception:
                    e = sys.exc_info()[1]
                    print('ERROR: %s' % e)
    except EOFError:
        print('exiting...')

    v.close()

if __name__ == '__main__':
    main()
