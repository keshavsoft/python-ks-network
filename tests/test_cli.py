from ks_network.cli import _print_table


def test_print_table_smoke(capsys):
    _print_table([{
        "name": "aditya",
        "type": "ethernet",
        "device": "eth0",
        "state": "active",
        "autoconnect": "yes",
        "priority": "100",
        "ip_address": "10.10.10.8/8",
    }])
    output = capsys.readouterr().out
    assert "aditya" in output
    assert "100" in output
    assert "10.10.10.8/8" in output
