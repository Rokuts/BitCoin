from bitcoin.rpc import RawProxy
import binascii, hashlib

def header_to_hash(header_hex: str) -> str:
    header_bin = binascii.unhexlify(header_hex)
    hash1 = hashlib.sha256(header_bin).digest()
    hash2 = hashlib.sha256(hash1).digest()
    # grąžinam reversed hex — kaip rodomas block hash exploreriuose
    return binascii.hexlify(hash2[::-1]).decode()

def check_block(block_hash: str):
    p = RawProxy()
    header = p.getblockheader(block_hash, False)  # grąžina header hex’ą
    calc_hash = header_to_hash(header)
    print("Given block hash:", block_hash)
    print("Calculated block hash:", calc_hash)
    if calc_hash == block_hash:
        print("Block hash is correct")
    else:
        print("Block hash mismatch")
        
def check_block_height(height: int):
    p = RawProxy()
    block_hash = p.getblockhash(height)
    print(f"Block height: {height}")
    print("Retrieved hash:", block_hash)
    print()
    check_block(block_hash)

if __name__ == "__main__":
    # pavyzdžiui:
    # bh = "000000000000000000006566c36d82cdd7871dc8856a0c62ab35c12296677dc6"
    # check_block(bh)

    print("\n-------------------------------\n")

    # Tikrinimas pagal aukštį
    blockheight = 926168
    # 000000000000000000010a4c30945b70a57b6da452dd13d49518d5f24db7ffed
    check_block_height(blockheight)