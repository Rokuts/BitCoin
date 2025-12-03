from bitcoin.rpc import RawProxy
from decimal import Decimal

# prisijungimas prie lokalaus node RPC
p = RawProxy()

txid = "4410c8d14ff9f87ceeed1d65cb58e7c7b2422b2d7529afc675208ce2ce09ed7d"

# gauti TX info JSON iš nodo
tx = p.getrawtransaction(txid, True)

# 1. suskaičiuoti outputs
total_out = Decimal(0)
for vout in tx["vout"]:
    total_out += Decimal(vout["value"])

# 2. suskaičiuoti inputs (prevouts)
total_in = Decimal(0)
for vin in tx["vin"]:
    prev_txid = vin["txid"]
    prev_vout_index = vin["vout"]

    prev_tx = p.getrawtransaction(prev_txid, True)
    prev_out_value = Decimal(prev_tx["vout"][prev_vout_index]["value"])

    total_in += prev_out_value

fee = total_in - total_out

print("Inputs sum:", total_in, "BTC")
print("Outputs sum:", total_out, "BTC")
print("Fee:", fee, "BTC")
