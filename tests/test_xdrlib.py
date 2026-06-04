#!/usr/bin/env python

from vxi11 import rpc


def test_packer_unpacker_round_trips_common_xdr_values():
    packer = rpc.Packer()

    packer.pack_uint(123456789)
    packer.pack_enum(rpc.CALL)
    packer.pack_string(b"instrument")
    packer.pack_opaque(b"\x01\x02\x03")
    packer.pack_auth((rpc.AUTH_NULL, rpc.make_auth_null()))

    unpacker = rpc.Unpacker(packer.get_buffer())

    assert unpacker.unpack_uint() == 123456789
    assert unpacker.unpack_enum() == rpc.CALL
    assert unpacker.unpack_string() == b"instrument"
    assert unpacker.unpack_opaque() == b"\x01\x02\x03"
    assert unpacker.unpack_auth() == (rpc.AUTH_NULL, b"")
    unpacker.done()


def test_callheader_round_trip():
    xid = 42
    prog = 0x0607AF
    vers = 1
    proc = 10
    cred = (rpc.AUTH_NULL, rpc.make_auth_null())
    verf = (rpc.AUTH_NULL, rpc.make_auth_null())

    packer = rpc.Packer()
    packer.pack_callheader(xid, prog, vers, proc, cred, verf)

    unpacker = rpc.Unpacker(packer.get_buffer())

    assert unpacker.unpack_callheader() == (xid, prog, vers, proc, cred, verf)
    unpacker.done()


def test_replyheader_round_trip():
    xid = 43
    verf = (rpc.AUTH_NULL, rpc.make_auth_null())

    packer = rpc.Packer()
    packer.pack_replyheader(xid, verf)

    unpacker = rpc.Unpacker(packer.get_buffer())

    assert unpacker.unpack_replyheader() == (xid, verf)
    unpacker.done()
