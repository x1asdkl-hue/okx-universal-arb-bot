import os
from dotenv import load_dotenv
load_dotenv()
EDGE_BPS=int(os.getenv("EDGE_BPS","12"))
MIN_NOTIONAL=float(os.getenv("MIN_NOTIONAL_USD","15"))
SIZE_FRACTION=float(os.getenv("SIZE_FRACTION","0.25"))
OKX_FLAG=int(os.getenv("OKX_FLAG","1"))
OKX_SYMBOLS=[s.strip() for s in os.getenv("OKX_SYMBOLS","BTC-USDT,ETH-USDT").split(",")]
EVM_CHAIN_IDS=[int(x) for x in os.getenv("ENABLED_EVM_CHAIN_IDS","8453").split(",") if x.strip()]
RPCS={cid: os.getenv(f"RPC_{cid}") for cid in EVM_CHAIN_IDS}
PRIVATE_KEY=os.getenv("PRIVATE_KEY","")
FLASH_ARB_ADDR=os.getenv("FLASH_ARB_ADDRESS","0xYourDeployedFlashArb")
PROFIT_RECEIVER=os.getenv("PROFIT_RECEIVER","0xYourEOA")
def flash_fee_bps_for_chain(cid:int)->float:
  val=os.getenv(f"FLASH_FEE_PCT_{cid}","0.05")
  try:return float(val)
  except:return 0.05
