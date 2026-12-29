from dataclasses import dataclass
from dataclasses import field
from typing import List
from typing import Optional

from telliot_core.apps.config import ConfigOptions
from telliot_core.model.base import Base


@dataclass
class EVMCurrency(Base):
    name: str
    symbol: str
    decimals: int


@dataclass
class Chain(Base):
    name: str
    chain: str
    network: str
    chain_id: int
    currency: EVMCurrency


default_chain_list = [
    Chain(
        chain_id=1,
        name="Ethereum Mainnet",
        chain="ETH",
        network="mainnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=137,
        name="Matic(Polygon) Mainnet",
        chain="Matic(Polygon)",
        network="mainnet",
        currency=EVMCurrency(name="Matic", symbol="MATIC", decimals=18),
    ),
    Chain(
        chain_id=42161,
        name="Arbitrum One",
        chain="Arbitrum",
        network="mainnet",
        currency=EVMCurrency(name="Arbitrum Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=10200,
        name="Chiado Testnet",
        chain="Chiado",
        network="testnet",
        currency=EVMCurrency(name="Chiado xDai", symbol="XDAI", decimals=18),
    ),
    Chain(
        chain_id=100,
        name="gnosis",
        chain="gnosis",
        network="mainnet",
        currency=EVMCurrency(name="xDai", symbol="XDAI", decimals=18),
    ),
    Chain(
        chain_id=10,
        name="optimism",
        chain="optimism",
        network="mainnet",
        currency=EVMCurrency(name="Optimism Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=314159,
        name="filecoin-calibration",
        chain="filecoin-calibration",
        network="testnet",
        currency=EVMCurrency(name="Testnet Filecoin", symbol="FIL", decimals=18),
    ),
    Chain(
        chain_id=314,
        name="filecoin",
        chain="filecoin",
        network="mainnet",
        currency=EVMCurrency(name="Filecoin", symbol="FIL", decimals=18),
    ),
    Chain(
        chain_id=11155111,
        name="Ethereum Testnet Sepolia",
        chain="sepolia",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=369,
        name="pulsechain",
        chain="pulsechain",
        network="mainnet",
        currency=EVMCurrency(name="PulseChain PLS", symbol="PLS", decimals=18),
    ),
    Chain(
        chain_id=943,
        name="pulsechain-testnet",
        chain="pulsechain-testnet",
        network="testnet",
        currency=EVMCurrency(name="PulseChain tPLS", symbol="tPLS", decimals=18),
    ),
    Chain(
        chain_id=5000,
        name="mantle",
        chain="mantle",
        network="mainnet",
        currency=EVMCurrency(name="Mantle", symbol="MNT", decimals=18),
    ),
    Chain(
        chain_id=59144,
        name="Linea",
        chain="Linea",
        network="mainnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=2522,
        name="Fraxtal Testnet",
        chain="Fraxtal Testnet",
        network="testnet",
        currency=EVMCurrency(name="Frax Ether", symbol="frxETH", decimals=18),
    ),
    Chain(
        chain_id=252,
        name="Fraxtal Mainnet",
        chain="Fraxtal Mainnet",
        network="mainnet",
        currency=EVMCurrency(name="Frax Ether", symbol="frxETH", decimals=18),
    ),
    Chain(
        chain_id=2046399126,
        name="Skale Europa Mainnet",
        chain="Skale Europa Mainnet",
        network="mainnet",
        currency=EVMCurrency(name="Skale Fuel", symbol="sFUEL", decimals=18),
    ),
    Chain(
        chain_id=59141,
        name="Linea Sepolia",
        chain="Linea Sepolia",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=324,
        name="zkSync Era Mainnet",
        chain="zkSync Era Mainnet",
        network="network",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=300,
        name="zkSync Era Sepolia Testnet",
        chain="zkSync Era Sepolia Testnet",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=80002,
        name="Polygon Amoy Testnet",
        chain="polygon-amoy",
        network="testnet",
        currency=EVMCurrency(name="Matic", symbol="MATIC", decimals=18),
    ),
    Chain(
        chain_id=11155420,
        name="Optimism Sepolia Testnet",
        chain="optimism-sepolia",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=421614,
        name="Arbitrum Sepolia Testnet",
        chain="arbitrum-sepolia",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=5003,
        name="Mantle Sepolia Testnet",
        chain="mantle-sepolia",
        network="testnet",
        currency=EVMCurrency(name="Mantle", symbol="MNT", decimals=18),
    ),
    Chain(
        chain_id=84532,
        name="Base Sepolia Testnet",
        chain="base-sepolia",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=60808,
        name="BOB",
        chain="BOB",
        network="mainnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=919,
        name="mode-sepolia-vtnhnpim72",
        chain="mode",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=808813,
        name="BOB Sepolia",
        chain="BOB",
        network="testnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=534352,
        name="Scroll",
        chain="scroll",
        network="mainnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
    Chain(
        chain_id=8453,
        name="Base",
        chain="base",
        network="mainnet",
        currency=EVMCurrency(name="Ether", symbol="ETH", decimals=18),
    ),
]


@dataclass
class ChainList(ConfigOptions):
    """returns chain information for the
    chain set in the telliot account

    Returns:
        currency, status...
    """

    chains: List[Chain] = field(default_factory=lambda: default_chain_list)

    def get_chain(self, chain: str = "ETH", network: str = "mainnet") -> Optional[Chain]:
        """Get chain"""

        for ch in self.chains:
            if chain.lower() in ch.chain.lower():
                if network.lower() in ch.network.lower():
                    return ch

        return None
