# Address label coverage

**[Release v2026.12.28](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/tag/v2026.12.28)** · Published 2026-12-27 at 20:48 UTC · SQLite schema v5 · [Manifest](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/download/v2026.12.28/manifest.json) · [Signature](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/download/v2026.12.28/manifest.sig)

[Changes](#release-changes) · [Attribution](#attribution) · [Chains](#chains) · [Categories](#categories) · [Entities](#entities) · [Counting rules](#counting-rules)

**99,142,086 address records** cover **458 entity labels** across **74 chain codes**. Bitcoin accounts for 88.64% of all records. The remaining 11,257,664 records span 73 other chain codes.

## Release changes

Compared with [v2026.12.27](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases/tag/v2026.12.27), the dataset grew by **45,995,875 records (86.55%)**. All additions were on Bitcoin. No previous address, chain and entity combination was removed.

| Metric | 2026-12-28 | 2026-12-27 | Change |
| --- | ---: | ---: | ---: |
| Address records | 99,142,086 | 53,146,211 | +45,995,875 |
| Distinct address strings | 99,127,276 | 53,131,403 | +45,995,873 |
| Address strings on multiple chains | 14,320 | 14,318 | +2 |
| Chain and address pairs with multiple entities | 0 | 0 | 0 |
| Chain codes | 74 | 74 | 0 |
| Entity labels | 458 | 458 | 0 |
| Categories | 12 | 12 | 0 |

Counts increased for 14 existing entity labels. The four largest increases are shown below. Each of these four labels gained a cluster inferred from one attributed seed address. The increase measures coverage in this release. It does not show how many wallets were created or how much activity changed.

| Entity label | Added records | Share of additions |
| --- | ---: | ---: |
| `coinbase` | 41,023,533 | 89.19% |
| `binance` | 3,510,059 | 7.63% |
| `coinpayments.net` | 1,441,016 | 3.13% |
| `mega darknet market` | 20,647 | 0.04% |
| Remaining increases | 620 | &lt;0.01% |

## Attribution

> [!IMPORTANT]
> A cluster label is an estimate. Membership alone cannot establish ownership, transaction intent or sanctions status. Check the original evidence before using a label in a decision.

| Evidence type | Records | Share | Change |
| --- | ---: | ---: | ---: |
| Inferred cluster membership | 87,873,429 | 88.63% | +45,995,871 |
| Address-level sources | 10,589,619 | 10.68% | +4 |
| Unspecified upstream source | 679,038 | 0.68% | 0 |

- **Inferred cluster membership** covers records attributed through WalletExplorer clusters.
- **Address-level sources** include exchange lists, reserve disclosures, public datasets and individual attribution reports. Evidence quality varies. This count includes 46 records with a generic provider name.
- **Unspecified upstream source** covers records imported without a named upstream provider.

## Chains

Chain codes follow the database. The counts use the stored chain only. An EVM label eligible for lookup on other networks is counted once per stored record.

| Chain code | Records | Share | Entities | Change |
| --- | ---: | ---: | ---: | ---: |
| `btc` | 87,884,422 | 88.64% | 414 | +45,995,875 |
| `eth` | 8,158,162 | 8.23% | 123 | 0 |
| `trx` | 2,615,111 | 2.64% | 58 | 0 |
| `wld` | 288,032 | 0.29% | 1 | 0 |
| `apt` | 101,932 | 0.10% | 3 | 0 |
| `doge` | 40,896 | 0.04% | 3 | 0 |
| `sol` | 16,796 | 0.02% | 3 | 0 |
| `op` | 11,906 | 0.01% | 3 | 0 |
| `avaxc` | 10,681 | 0.01% | 3 | 0 |
| `fil` | 4,306 | &lt;0.01% | 1 | 0 |

<details>
<summary>Show the remaining 64 chain codes</summary>

| Chain code | Records | Share | Entities | Change |
| --- | ---: | ---: | ---: | ---: |
| `robinhood` | 4,095 | &lt;0.01% | 2 | 0 |
| `bsc` | 1,845 | &lt;0.01% | 8 | 0 |
| `base` | 696 | &lt;0.01% | 3 | 0 |
| `arb` | 420 | &lt;0.01% | 54 | 0 |
| `polygon` | 393 | &lt;0.01% | 62 | 0 |
| `okc` | 380 | &lt;0.01% | 1 | 0 |
| `aelf` | 264 | &lt;0.01% | 1 | 0 |
| `fevm` | 253 | &lt;0.01% | 1 | 0 |
| `ton` | 234 | &lt;0.01% | 3 | 0 |
| `sui` | 177 | &lt;0.01% | 3 | 0 |
| `xlayer` | 136 | &lt;0.01% | 1 | 0 |
| `ltc` | 114 | &lt;0.01% | 3 | 0 |
| `xrp` | 109 | &lt;0.01% | 3 | 0 |
| `starknet` | 94 | &lt;0.01% | 1 | 0 |
| `statemint` | 68 | &lt;0.01% | 3 | 0 |
| `bch` | 50 | &lt;0.01% | 2 | 0 |
| `etc` | 43 | &lt;0.01% | 1 | 0 |
| `xlm` | 36 | &lt;0.01% | 1 | 0 |
| `mtl` | 34 | &lt;0.01% | 2 | 0 |
| `eos` | 33 | &lt;0.01% | 3 | 0 |
| `sonic` | 27 | &lt;0.01% | 2 | 0 |
| `near` | 23 | &lt;0.01% | 1 | 0 |
| `zksyncera` | 23 | &lt;0.01% | 3 | 0 |
| `hype` | 20 | &lt;0.01% | 2 | 0 |
| `algo` | 19 | &lt;0.01% | 1 | 0 |
| `linea` | 19 | &lt;0.01% | 3 | 0 |
| `manta` | 19 | &lt;0.01% | 2 | 0 |
| `arc` | 18 | &lt;0.01% | 1 | 0 |
| `seievm` | 18 | &lt;0.01% | 2 | 0 |
| `celo` | 15 | &lt;0.01% | 2 | 0 |
| `plasma` | 15 | &lt;0.01% | 2 | 0 |
| `hbar` | 11 | &lt;0.01% | 2 | 0 |
| `zec` | 11 | &lt;0.01% | 1 | 0 |
| `chz2` | 10 | &lt;0.01% | 1 | 0 |
| `fet` | 9 | &lt;0.01% | 1 | 0 |
| `ron` | 9 | &lt;0.01% | 1 | 0 |
| `avax` | 8 | &lt;0.01% | 2 | 0 |
| `scroll` | 8 | &lt;0.01% | 2 | 0 |
| `enj` | 7 | &lt;0.01% | 1 | 0 |
| `kaia` | 7 | &lt;0.01% | 2 | 0 |
| `plume` | 7 | &lt;0.01% | 1 | 0 |
| `allora` | 6 | &lt;0.01% | 1 | 0 |
| `atom` | 6 | &lt;0.01% | 1 | 0 |
| `bera` | 6 | &lt;0.01% | 2 | 0 |
| `kavaevm` | 5 | &lt;0.01% | 2 | 0 |
| `monad` | 5 | &lt;0.01% | 1 | 0 |
| `opbnb` | 5 | &lt;0.01% | 1 | 0 |
| `stable` | 4 | &lt;0.01% | 1 | 0 |
| `zksynclite` | 4 | &lt;0.01% | 1 | 0 |
| `arb_nova` | 3 | &lt;0.01% | 1 | 0 |
| `axl` | 3 | &lt;0.01% | 1 | 0 |
| `xtz` | 3 | &lt;0.01% | 1 | 0 |
| `cyber` | 2 | &lt;0.01% | 1 | 0 |
| `dot` | 2 | &lt;0.01% | 1 | 0 |
| `gensyn` | 2 | &lt;0.01% | 1 | 0 |
| `ab` | 1 | &lt;0.01% | 1 | 0 |
| `avaxp` | 1 | &lt;0.01% | 1 | 0 |
| `chr` | 1 | &lt;0.01% | 1 | 0 |
| `codex` | 1 | &lt;0.01% | 1 | 0 |
| `corn` | 1 | &lt;0.01% | 1 | 0 |
| `dydx` | 1 | &lt;0.01% | 1 | 0 |
| `hemi` | 1 | &lt;0.01% | 1 | 0 |
| `soph` | 1 | &lt;0.01% | 1 | 0 |
| `xdc` | 1 | &lt;0.01% | 1 | 0 |

</details>

## Categories

Select a category to see its entity labels. Each entity has one category. Tags are excluded from category counts.

| Category | Entities | Records | Share | Change |
| --- | ---: | ---: | ---: | ---: |
| [`exchange`](#exchange) | 174 | 72,928,988 | 73.56% | +44,534,150 |
| [`service`](#service) | 41 | 18,266,158 | 18.42% | +1,441,016 |
| [`darknet_market`](#darknet-market) | 22 | 3,645,685 | 3.68% | +20,709 |
| [`gambling`](#gambling) | 40 | 3,128,618 | 3.16% | 0 |
| [`entity`](#entity) | 88 | 584,978 | 0.59% | 0 |
| [`mixer`](#mixer) | 3 | 491,281 | 0.50% | 0 |
| [`mining_pool`](#mining-pool) | 12 | 93,646 | 0.09% | 0 |
| [`bitcoin_book`](#bitcoin-book) | 51 | 2,624 | &lt;0.01% | 0 |
| [`investment_firm`](#investment-firm) | 22 | 91 | &lt;0.01% | 0 |
| [`technology_company`](#technology-company) | 2 | 9 | &lt;0.01% | 0 |
| [`market_maker`](#market-maker) | 2 | 7 | &lt;0.01% | 0 |
| [`government`](#government) | 1 | 1 | &lt;0.01% | 0 |

## Entities

Labels use the spelling stored in SQLite. Expand a group to view its full ranking. **Top chain** is the chain code with the most records for that label.

### Exchange

<details>
<summary>174 entities · 72,928,988 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `coinbase` | 41,023,611 | +41,023,533 | 1 | `btc` |
| `binance` | 14,387,921 | +3,510,059 | 59 | `eth` |
| `kraken` | 2,423,463 | +73 | 2 | `btc` |
| `bybit` | 2,022,419 | +418 | 42 | `btc` |
| `bittrex` | 1,650,294 | 0 | 1 | `btc` |
| `htx` | 1,383,203 | +18 | 6 | `btc` |
| `localbitcoins` | 1,299,117 | 0 | 1 | `btc` |
| `luno` | 1,165,377 | 0 | 1 | `btc` |
| `poloniex` | 1,083,599 | +5 | 5 | `btc` |
| `okx` | 679,298 | 0 | 27 | `trx` |
| `btc-e` | 659,308 | 0 | 1 | `btc` |
| `bitstamp` | 616,473 | 0 | 2 | `btc` |
| `mercadobitcoin` | 451,346 | 0 | 1 | `btc` |
| `bitcoin.de` | 413,092 | 0 | 1 | `btc` |
| `cryptsy` | 393,973 | 0 | 1 | `btc` |
| `yobit` | 263,074 | 0 | 1 | `btc` |
| `bitzlato` | 256,311 | 0 | 1 | `btc` |
| `coinspot` | 253,138 | +15 | 1 | `btc` |
| `cex.io` | 238,265 | 0 | 4 | `btc` |
| `hitbtc` | 194,826 | 0 | 1 | `btc` |
| `bleutrade` | 162,933 | 0 | 1 | `btc` |
| `okcoin` | 159,109 | 0 | 2 | `btc` |
| `bter` | 129,896 | 0 | 1 | `btc` |
| `btcc` | 122,955 | 0 | 1 | `btc` |
| `anxpro` | 122,166 | 0 | 1 | `btc` |
| `365cash` | 90,585 | +16 | 1 | `btc` |
| `hashnest` | 85,590 | 0 | 1 | `btc` |
| `bitfinex` | 84,402 | 0 | 5 | `btc` |
| `btctrade` | 83,724 | 0 | 1 | `btc` |
| `quidax` | 78,456 | +8 | 1 | `btc` |
| `coinmotion` | 74,522 | +5 | 1 | `btc` |
| `virwox` | 68,662 | 0 | 1 | `btc` |
| `maicoin` | 57,770 | 0 | 1 | `btc` |
| `paxful` | 55,248 | 0 | 1 | `btc` |
| `cavirtex` | 53,102 | 0 | 1 | `btc` |
| `bx.in.th` | 48,571 | 0 | 1 | `btc` |
| `matbea` | 47,296 | 0 | 1 | `btc` |
| `fixedfloat` | 45,651 | 0 | 1 | `btc` |
| `coinhako` | 42,126 | 0 | 1 | `btc` |
| `c-cex` | 41,009 | 0 | 1 | `btc` |
| `therocktrading` | 38,795 | 0 | 1 | `btc` |
| `blocktrades.us` | 34,461 | 0 | 1 | `btc` |
| `vircurex` | 33,442 | 0 | 1 | `btc` |
| `bitbargain` | 31,427 | 0 | 1 | `btc` |
| `bit-x` | 27,937 | 0 | 1 | `btc` |
| `bitbay` | 26,014 | 0 | 1 | `btc` |
| `campbx` | 22,532 | 0 | 1 | `btc` |
| `fybsg` | 20,504 | 0 | 1 | `btc` |
| `btcmarkets` | 15,260 | 0 | 1 | `btc` |
| `vaultoro` | 13,713 | 0 | 1 | `btc` |
| `coins-e` | 11,221 | 0 | 1 | `btc` |
| `igot` | 11,220 | 0 | 1 | `btc` |
| `exmo` | 8,435 | 0 | 3 | `btc` |
| `796` | 7,848 | 0 | 1 | `btc` |
| `btc38` | 7,585 | 0 | 1 | `btc` |
| `litebit.eu` | 7,109 | 0 | 1 | `btc` |
| `happycoins` | 6,831 | 0 | 1 | `btc` |
| `lakebtc` | 6,046 | 0 | 1 | `btc` |
| `coinomat` | 5,481 | 0 | 1 | `btc` |
| `coinmate` | 5,297 | 0 | 1 | `btc` |
| `bitvc` | 5,024 | 0 | 1 | `btc` |
| `spectrocoin` | 4,707 | 0 | 1 | `btc` |
| `coincafe` | 4,576 | 0 | 1 | `btc` |
| `bitkonan` | 4,530 | 0 | 1 | `btc` |
| `quadrigacx` | 4,517 | 0 | 1 | `btc` |
| `orderbook` | 4,377 | 0 | 1 | `btc` |
| `bitcurex` | 4,355 | 0 | 1 | `btc` |
| `mexbt` | 4,232 | 0 | 1 | `btc` |
| `foxbit` | 3,670 | 0 | 1 | `btc` |
| `banx` | 3,622 | 0 | 1 | `btc` |
| `korbit` | 3,580 | 0 | 2 | `btc` |
| `coingi` | 2,841 | 0 | 1 | `btc` |
| `chbtc` | 2,744 | 0 | 1 | `btc` |
| `coinarch` | 2,713 | 0 | 1 | `btc` |
| `clevercoin` | 2,614 | 0 | 1 | `btc` |
| `bitcoinvietnam.com.vn` | 2,276 | 0 | 1 | `btc` |
| `indacoin` | 2,221 | 0 | 1 | `btc` |
| `gatecoin` | 1,711 | 0 | 1 | `btc` |
| `coinchimp` | 1,704 | 0 | 1 | `btc` |
| `cointrader` | 1,497 | 0 | 1 | `btc` |
| `bitso` | 1,188 | 0 | 1 | `btc` |
| `cryptonit` | 1,098 | 0 | 1 | `btc` |
| `ccedk` | 1,040 | 0 | 1 | `btc` |
| `empoex` | 741 | 0 | 1 | `btc` |
| `usecryptos` | 700 | 0 | 1 | `btc` |
| `coinbroker` | 668 | 0 | 1 | `btc` |
| `bitkub` | 524 | 0 | 5 | `eth` |
| `bitget` | 307 | 0 | 6 | `eth` |
| `kucoin` | 271 | 0 | 6 | `btc` |
| `bitmex` | 234 | 0 | 3 | `btc` |
| `osl hk` | 126 | 0 | 3 | `eth` |
| `gate` | 110 | 0 | 6 | `eth` |
| `mt. gox` | 79 | 0 | 1 | `btc` |
| `btradeaustralia` | 78 | 0 | 1 | `btc` |
| `coindcx` | 73 | 0 | 5 | `eth` |
| `mexc` | 66 | 0 | 6 | `btc` |
| `blofin` | 65 | 0 | 5 | `btc` |
| `weex` | 62 | 0 | 5 | `eth` |
| `pionex` | 61 | 0 | 4 | `btc` |
| `swissborg` | 53 | 0 | 5 | `eth` |
| `osl` | 48 | 0 | 4 | `eth` |
| `deribit` | 43 | 0 | 2 | `eth` |
| `tothemoon` | 41 | 0 | 5 | `eth` |
| `simplecoin.cz` | 39 | 0 | 1 | `btc` |
| `coinsquare` | 33 | 0 | 2 | `eth` |
| `indodax` | 31 | 0 | 5 | `eth` |
| `maskex` | 30 | 0 | 3 | `eth` |
| `bitunix` | 27 | 0 | 5 | `trx` |
| `bingx` | 23 | 0 | 6 | `eth` |
| `nexo` | 23 | 0 | 3 | `eth` |
| `cryptocom` | 22 | 0 | 4 | `btc` |
| `gemini` | 22 | 0 | 2 | `btc` |
| `bitvavo` | 20 | 0 | 3 | `btc` |
| `coinw` | 19 | 0 | 3 | `eth` |
| `cygnus btc` | 19 | 0 | 1 | `btc` |
| `coin8` | 18 | 0 | 4 | `btc` |
| `coinex` | 18 | 0 | 3 | `eth` |
| `latoken` | 17 | 0 | 4 | `eth` |
| `phemex` | 16 | 0 | 5 | `eth` |
| `websea` | 16 | 0 | 5 | `arb` |
| `woo` | 16 | 0 | 5 | `arb` |
| `hashkey exchange` | 15 | 0 | 5 | `btc` |
| `biconomy` | 14 | 0 | 4 | `btc` |
| `flipster` | 13 | 0 | 5 | `eth` |
| `probit` | 13 | 0 | 4 | `btc` |
| `sclite` | 13 | 0 | 3 | `eth` |
| `hotbit` | 12 | 0 | 5 | `arb` |
| `robinhood` | 12 | 0 | 4 | `eth` |
| `valr` | 12 | 0 | 3 | `btc` |
| `fastex` | 11 | 0 | 4 | `eth` |
| `hotcoin` | 11 | 0 | 5 | `eth` |
| `klever exchange` | 11 | 0 | 3 | `eth` |
| `toobit` | 11 | 0 | 2 | `btc` |
| `gate us` | 10 | 0 | 5 | `arb` |
| `levex` | 10 | 0 | 4 | `eth` |
| `bitmark` | 9 | 0 | 2 | `eth` |
| `bitrue` | 9 | 0 | 4 | `btc` |
| `bitvenus` | 9 | 0 | 3 | `eth` |
| `hashkey` | 9 | 0 | 5 | `arb` |
| `cake defi` | 8 | 0 | 3 | `eth` |
| `p2pb2b` | 8 | 0 | 3 | `eth` |
| `bitkan` | 7 | 0 | 4 | `btc` |
| `bitlo` | 7 | 0 | 3 | `eth` |
| `nonkyc` | 7 | 0 | 4 | `arb` |
| `orangex` | 7 | 0 | 2 | `btc` |
| `bigone` | 6 | 0 | 3 | `eth` |
| `brasil bitcoin` | 6 | 0 | 4 | `btc` |
| `fire` | 6 | 0 | 2 | `btc` |
| `hibt` | 6 | 0 | 3 | `trx` |
| `nbx` | 6 | 0 | 2 | `eth` |
| `ourbit` | 6 | 0 | 4 | `eth` |
| `zoomex` | 6 | 0 | 5 | `eth` |
| `bitcointry` | 5 | 0 | 3 | `eth` |
| `bytedex` | 5 | 0 | 2 | `btc` |
| `coinstore` | 5 | 0 | 4 | `trx` |
| `exchanging.ir` | 5 | 0 | 1 | `btc` |
| `arkham exchange` | 4 | 0 | 2 | `eth` |
| `backpack` | 4 | 0 | 1 | `btc` |
| `bydfi` | 4 | 0 | 2 | `btc` |
| `webot` | 4 | 0 | 3 | `btc` |
| `binance.us` | 3 | 0 | 1 | `eth` |
| `grovex` | 3 | 0 | 3 | `arb` |
| `tapbit` | 3 | 0 | 2 | `btc` |
| `tradeogre` | 3 | 0 | 3 | `eth` |
| `21.co` | 2 | 0 | 1 | `btc` |
| `bitcoinp2p` | 2 | 0 | 1 | `btc` |
| `bitomato` | 2 | 0 | 2 | `btc` |
| `lbank` | 2 | 0 | 2 | `btc` |
| `niza` | 2 | 0 | 2 | `btc` |
| `bitmake` | 1 | 0 | 1 | `btc` |
| `btse` | 1 | 0 | 1 | `btc` |
| `coinimal` | 1 | 0 | 1 | `btc` |
| `exchange-credit.ru` | 1 | 0 | 1 | `btc` |
| `urdubit` | 1 | 0 | 1 | `btc` |

</details>

### Service

<details>
<summary>41 entities · 18,266,158 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `coinpayments.net` | 11,017,894 | +1,441,016 | 1 | `btc` |
| `xapo.com` | 2,184,554 | 0 | 1 | `btc` |
| `cubits.com` | 1,630,483 | 0 | 1 | `btc` |
| `cryptonator.com` | 1,000,407 | 0 | 1 | `btc` |
| `bitpay.com` | 686,483 | 0 | 1 | `btc` |
| `cryptopay.me` | 410,922 | 0 | 1 | `btc` |
| `vip72.com` | 287,684 | 0 | 1 | `btc` |
| `coinjar.com` | 207,679 | 0 | 1 | `btc` |
| `coinkite.com` | 115,760 | 0 | 1 | `btc` |
| `holytransaction.com` | 112,149 | 0 | 1 | `btc` |
| `bitcoinwallet.com` | 93,351 | 0 | 1 | `btc` |
| `bitoex.com` | 87,424 | 0 | 1 | `btc` |
| `btcjam.com` | 82,695 | 0 | 1 | `btc` |
| `moonbit.co.in` | 51,200 | 0 | 1 | `btc` |
| `haobtc.com` | 50,970 | 0 | 1 | `btc` |
| `purse.io` | 32,824 | 0 | 1 | `btc` |
| `oklink.com` | 30,187 | 0 | 1 | `btc` |
| `paymium.com` | 25,701 | 0 | 1 | `btc` |
| `loanbase.com` | 22,597 | 0 | 1 | `btc` |
| `crimenetwork.co` | 21,995 | 0 | 1 | `btc` |
| `faucetbox.com` | 21,684 | 0 | 1 | `btc` |
| `changetip.com` | 15,905 | 0 | 1 | `btc` |
| `coinapult.com` | 15,589 | 0 | 1 | `btc` |
| `cryptostocks.com` | 12,494 | 0 | 1 | `btc` |
| `epay.info` | 9,136 | 0 | 1 | `btc` |
| `genesis-mining.com` | 8,938 | 0 | 1 | `btc` |
| `bitbond.com` | 6,790 | 0 | 1 | `btc` |
| `doctordmarket` | 5,762 | 0 | 1 | `btc` |
| `btcpop.co` | 3,485 | 0 | 1 | `btc` |
| `coinurl.com` | 2,998 | 0 | 1 | `btc` |
| `bitnz.com` | 2,618 | 0 | 1 | `btc` |
| `bitclix.com` | 2,023 | 0 | 1 | `btc` |
| `gocelery.com` | 1,948 | 0 | 1 | `btc` |
| `btclend.org` | 1,713 | 0 | 1 | `btc` |
| `bylls.com` | 1,314 | 0 | 1 | `btc` |
| `watchmybit.com` | 614 | 0 | 1 | `btc` |
| `vic-socks.to` | 125 | 0 | 1 | `btc` |
| `securevpn.to` | 57 | 0 | 1 | `btc` |
| `strongcoin.com` | 3 | 0 | 1 | `btc` |
| `coinworker.com` | 2 | 0 | 1 | `btc` |
| `coinbox.me` | 1 | 0 | 1 | `btc` |

</details>

### Darknet market

<details>
<summary>22 entities · 3,645,685 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `orb11ta.com` | 611,546 | +49 | 1 | `btc` |
| `agora market` | 498,001 | 0 | 1 | `btc` |
| `evolution market` | 420,615 | 0 | 1 | `btc` |
| `silk road` | 372,787 | 0 | 1 | `btc` |
| `kraken market` | 371,658 | +13 | 1 | `btc` |
| `silk road 2` | 350,036 | 0 | 1 | `btc` |
| `omg!omg! market` | 248,319 | 0 | 1 | `btc` |
| `alphabay market` | 196,927 | 0 | 1 | `btc` |
| `nucleus market` | 164,860 | 0 | 1 | `btc` |
| `abraxas market` | 119,119 | 0 | 1 | `btc` |
| `cts_store` | 103,609 | 0 | 1 | `btc` |
| `sheep marketplace` | 53,639 | 0 | 1 | `btc` |
| `blackbank market` | 50,878 | 0 | 1 | `btc` |
| `middle earth marketplace` | 34,149 | 0 | 1 | `btc` |
| `mega darknet market` | 20,649 | +20,647 | 1 | `btc` |
| `blue sky marketplace` | 18,997 | 0 | 1 | `btc` |
| `german plaza market` | 4,629 | 0 | 1 | `btc` |
| `cannabis road market` | 2,829 | 0 | 1 | `btc` |
| `babylon market` | 1,471 | 0 | 1 | `btc` |
| `green road market` | 965 | 0 | 1 | `btc` |
| `black sprut` | 1 | 0 | 1 | `btc` |
| `hydra market` | 1 | 0 | 1 | `btc` |

</details>

### Gambling

<details>
<summary>40 entities · 3,128,618 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `999dice.com` | 813,818 | 0 | 1 | `btc` |
| `coingaming.io` | 659,822 | 0 | 1 | `btc` |
| `satoshimines.com` | 269,350 | 0 | 1 | `btc` |
| `primedice.com` | 204,797 | 0 | 1 | `btc` |
| `nitrogensports.eu` | 197,164 | 0 | 1 | `btc` |
| `cloudbet.com` | 136,538 | 0 | 1 | `btc` |
| `pocketdice.io` | 124,987 | 0 | 1 | `btc` |
| `fortunejack.com` | 120,563 | 0 | 1 | `btc` |
| `secondstrade.com` | 96,890 | 0 | 1 | `btc` |
| `bitzino.com` | 78,849 | 0 | 1 | `btc` |
| `rollin.io` | 74,602 | 0 | 1 | `btc` |
| `bitcoinvideocasino.com` | 46,736 | 0 | 1 | `btc` |
| `satoshidice.com` | 43,936 | 0 | 1 | `btc` |
| `safedice.com` | 35,573 | 0 | 1 | `btc` |
| `satoshibet.com` | 32,701 | 0 | 1 | `btc` |
| `swcpoker.eu` | 32,017 | 0 | 1 | `btc` |
| `betcoin.ag` | 30,318 | 0 | 1 | `btc` |
| `coinroll.com` | 22,304 | 0 | 1 | `btc` |
| `crypto-games.net` | 18,489 | 0 | 1 | `btc` |
| `anonibet.com` | 15,965 | 0 | 1 | `btc` |
| `satoshiroulette.com` | 10,901 | 0 | 1 | `btc` |
| `btcoracle.com` | 9,122 | 0 | 1 | `btc` |
| `peerbet.org` | 7,857 | 0 | 1 | `btc` |
| `777coin.com` | 5,966 | 0 | 1 | `btc` |
| `satoshicircle.com` | 4,996 | 0 | 1 | `btc` |
| `coinichiwa.com` | 4,338 | 0 | 1 | `btc` |
| `betcoin.tm` | 4,292 | 0 | 1 | `btc` |
| `betmoose.com` | 4,166 | 0 | 1 | `btc` |
| `jetwin.com` | 3,840 | 0 | 1 | `btc` |
| `bitzillions.com` | 3,609 | 0 | 1 | `btc` |
| `yabtcl.com` | 3,247 | 0 | 1 | `btc` |
| `coinroyale.com` | 2,981 | 0 | 1 | `btc` |
| `satoshi-karoshi.com` | 2,961 | 0 | 1 | `btc` |
| `betchain` | 1,508 | 0 | 1 | `btc` |
| `bitstarz.com` | 1,076 | 0 | 1 | `btc` |
| `fairproof.com` | 729 | 0 | 1 | `btc` |
| `dicenow.com` | 648 | 0 | 1 | `btc` |
| `dicecoin.io` | 390 | 0 | 1 | `btc` |
| `bitcoinpokertables.com` | 293 | 0 | 1 | `btc` |
| `minefield.bitcoinlab.org` | 279 | 0 | 1 | `btc` |

</details>

### Entity

<details>
<summary>88 entities · 584,978 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `instawallet.org` | 109,151 | 0 | 1 | `btc` |
| `mintpal.com` | 85,634 | 0 | 1 | `btc` |
| `pandoraopenmarket` | 55,757 | 0 | 1 | `btc` |
| `justcoin.com` | 36,349 | 0 | 1 | `btc` |
| `mcxnow.com` | 35,453 | 0 | 1 | `btc` |
| `sealswithclubs.eu` | 30,965 | 0 | 1 | `btc` |
| `btcdice.com` | 26,643 | 0 | 1 | `btc` |
| `coin-swap.net` | 17,705 | 0 | 1 | `btc` |
| `bitaces.me` | 16,808 | 0 | 1 | `btc` |
| `bitmit.net` | 15,757 | 0 | 1 | `btc` |
| `inputs.io` | 14,566 | 0 | 1 | `btc` |
| `crypto-trade.com` | 9,512 | 0 | 1 | `btc` |
| `cryptorush.in` | 9,165 | 0 | 1 | `btc` |
| `vaultofsatoshi.com` | 8,120 | 0 | 1 | `btc` |
| `btcguild.com` | 7,865 | 0 | 1 | `btc` |
| `betcoins.net` | 7,479 | 0 | 1 | `btc` |
| `bitcoin-roulette.com` | 6,477 | 0 | 1 | `btc` |
| `allcoin.com` | 6,310 | 0 | 1 | `btc` |
| `coin.mx` | 6,242 | 0 | 1 | `btc` |
| `bitcoin-24.com` | 6,020 | 0 | 1 | `btc` |
| `mybitcoin.com` | 4,909 | 0 | 1 | `btc` |
| `allcrypt.com` | 4,775 | 0 | 1 | `btc` |
| `masterxchange.com` | 4,605 | 0 | 1 | `btc` |
| `bitelfin.com` | 4,451 | 0 | 1 | `btc` |
| `bitcoinica.com` | 4,279 | 0 | 1 | `btc` |
| `betsofbitco.in` | 3,861 | 0 | 1 | `btc` |
| `bitoomba.com` | 3,121 | 0 | 1 | `btc` |
| `bityes.com` | 3,086 | 0 | 1 | `btc` |
| `ice-dice.com` | 2,760 | 0 | 1 | `btc` |
| `comkort.com` | 2,645 | 0 | 1 | `btc` |
| `coinmkt.com` | 2,575 | 0 | 1 | `btc` |
| `dicebitco.in` | 2,355 | 0 | 1 | `btc` |
| `coin-sweeper.com` | 1,992 | 0 | 1 | `btc` |
| `playt.in` | 1,812 | 0 | 1 | `btc` |
| `bitcash.cz` | 1,805 | 0 | 1 | `btc` |
| `btcexchange.ro` | 1,699 | 0 | 1 | `btc` |
| `admiralcoin.com` | 1,693 | 0 | 1 | `btc` |
| `crimenetwork.cc` | 1,416 | 0 | 1 | `btc` |
| `chainroll.com` | 1,315 | 0 | 1 | `btc` |
| `dgex.com` | 1,277 | 0 | 1 | `btc` |
| `btcst.com-pirateat40` | 1,246 | 0 | 1 | `btc` |
| `bitcoinwebank.com` | 1,244 | 0 | 1 | `btc` |
| `pocketrocketscasino.eu` | 1,189 | 0 | 1 | `btc` |
| `btct.com` | 1,178 | 0 | 1 | `btc` |
| `dadice.com` | 1,176 | 0 | 1 | `btc` |
| `just-dice.com` | 981 | 0 | 1 | `btc` |
| `cryptolocker` | 968 | 0 | 1 | `btc` |
| `cryptobounty.com` | 950 | 0 | 1 | `btc` |
| `updown.bt` | 665 | 0 | 1 | `btc` |
| `dagensia.eu` | 643 | 0 | 1 | `btc` |
| `mpex.co` | 604 | 0 | 1 | `btc` |
| `50btc.com` | 574 | 0 | 1 | `btc` |
| `cloudhashing.com` | 572 | 0 | 1 | `btc` |
| `europex.eu` | 527 | 0 | 1 | `btc` |
| `everydice.com` | 515 | 0 | 1 | `btc` |
| `smenarnabitcoin.cz` | 512 | 0 | 1 | `btc` |
| `brawker.com` | 499 | 0 | 1 | `btc` |
| `10xbitco.in` | 473 | 0 | 1 | `btc` |
| `ponzicoin.co` | 380 | 0 | 1 | `btc` |
| `birwo.com` | 377 | 0 | 1 | `btc` |
| `suzukidice.com` | 341 | 0 | 1 | `btc` |
| `crimenetwork.biz` | 295 | 0 | 1 | `btc` |
| `polmine.pl` | 280 | 0 | 1 | `btc` |
| `bitmillions.com` | 170 | 0 | 1 | `btc` |
| `betcoindice.tm` | 77 | 0 | 1 | `btc` |
| `diceoncrack.com` | 28 | 0 | 1 | `btc` |
| `actioncrypto.com` | 20 | 0 | 1 | `btc` |
| `asicminer` | 15 | 0 | 1 | `btc` |
| `pinballcoin.com` | 12 | 0 | 1 | `btc` |
| `genesis trading` | 10 | 0 | 1 | `eth` |
| `luckyb.it` | 7 | 0 | 1 | `btc` |
| `fbi - dprk` | 6 | 0 | 1 | `btc` |
| `id capital` | 5 | 0 | 3 | `eth` |
| `paradigm capital` | 5 | 0 | 1 | `eth` |
| `coin98 venture` | 4 | 0 | 3 | `eth` |
| `silk road - fbi seized funds` | 4 | 0 | 1 | `btc` |
| `chain capital` | 3 | 0 | 2 | `eth` |
| `deepbit.net` | 2 | 0 | 1 | `btc` |
| `delphi digital` | 2 | 0 | 1 | `eth` |
| `dispenser.tf` | 2 | 0 | 1 | `btc` |
| `akg ventures` | 1 | 0 | 1 | `eth` |
| `block one` | 1 | 0 | 1 | `eth` |
| `crimenet.biz` | 1 | 0 | 1 | `btc` |
| `cryptcominer.com` | 1 | 0 | 1 | `btc` |
| `cryptomine.io` | 1 | 0 | 1 | `btc` |
| `leancy.com` | 1 | 0 | 1 | `btc` |
| `multi chain capital` | 1 | 0 | 1 | `eth` |
| `plutus vc` | 1 | 0 | 1 | `eth` |

</details>

### Mixer

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `helix mixer` | 246,116 | 0 | 1 | `btc` |
| `bitcoin fog` | 244,975 | 0 | 1 | `btc` |
| `bitlaunder` | 190 | 0 | 1 | `btc` |

### Mining pool

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `btccpool` | 65,125 | 0 | 1 | `btc` |
| `slushpool.com` | 12,764 | 0 | 1 | `btc` |
| `bw.com` | 6,400 | 0 | 1 | `btc` |
| `ghash.io` | 5,934 | 0 | 1 | `btc` |
| `eligius.st` | 1,032 | 0 | 1 | `btc` |
| `antpool.com` | 847 | 0 | 1 | `btc` |
| `eclipsemc.com` | 603 | 0 | 1 | `btc` |
| `bitminter.com` | 532 | 0 | 1 | `btc` |
| `kncminer.com` | 297 | 0 | 1 | `btc` |
| `bitfury.org` | 75 | 0 | 1 | `btc` |
| `kano.is` | 23 | 0 | 1 | `btc` |
| `telco214` | 14 | 0 | 1 | `btc` |

### Bitcoin book

<details>
<summary>51 entities · 2,624 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `chakra` | 2,224 | 0 | 1 | `btc` |
| `circlebtcseed` | 100 | 0 | 1 | `btc` |
| `lorenzo` | 41 | 0 | 1 | `btc` |
| `esbtc` | 33 | 0 | 1 | `btc` |
| `lorenzo enzobtc` | 31 | 0 | 1 | `btc` |
| `merlin` | 31 | 0 | 1 | `btc` |
| `ainn` | 18 | 0 | 1 | `btc` |
| `xlink` | 15 | 0 | 1 | `btc` |
| `bsquaredbtc` | 13 | 0 | 1 | `btc` |
| `gate btc` | 13 | 0 | 1 | `btc` |
| `bitlayerbridge` | 9 | 0 | 1 | `btc` |
| `allo` | 7 | 0 | 1 | `btc` |
| `obelisk` | 7 | 0 | 1 | `btc` |
| `nexusbtc` | 6 | 0 | 1 | `btc` |
| `pstake btc` | 6 | 0 | 1 | `btc` |
| `hopemoney` | 5 | 0 | 1 | `btc` |
| `echomonadebtc` | 4 | 0 | 1 | `btc` |
| `hemi btc` | 4 | 0 | 1 | `btc` |
| `roup` | 4 | 0 | 1 | `btc` |
| `bitget btc` | 3 | 0 | 1 | `btc` |
| `bitstable` | 3 | 0 | 1 | `btc` |
| `garden` | 3 | 0 | 1 | `btc` |
| `multibit` | 3 | 0 | 1 | `btc` |
| `tezos btc` | 3 | 0 | 1 | `btc` |
| `bevm` | 2 | 0 | 1 | `btc` |
| `echo mbtc` | 2 | 0 | 1 | `btc` |
| `imbtc` | 2 | 0 | 1 | `btc` |
| `kraken btc` | 2 | 0 | 1 | `btc` |
| `leadfi leadbtc` | 2 | 0 | 1 | `btc` |
| `magpie` | 2 | 0 | 1 | `btc` |
| `mento` | 2 | 0 | 1 | `btc` |
| `nervenetworkbridge` | 2 | 0 | 1 | `btc` |
| `sodex` | 2 | 0 | 1 | `btc` |
| `subfrost` | 2 | 0 | 1 | `btc` |
| `tronbtc` | 2 | 0 | 1 | `btc` |
| `avalance btc` | 1 | 0 | 1 | `btc` |
| `bimacdp` | 1 | 0 | 1 | `btc` |
| `binance btc` | 1 | 0 | 1 | `btc` |
| `boringdao` | 1 | 0 | 1 | `btc` |
| `bsquaredbrc20` | 1 | 0 | 1 | `btc` |
| `indiacovid` | 1 | 0 | 1 | `btc` |
| `jbtc` | 1 | 0 | 1 | `btc` |
| `magiceden` | 1 | 0 | 1 | `btc` |
| `okx xbtc` | 1 | 0 | 1 | `btc` |
| `prosper` | 1 | 0 | 1 | `btc` |
| `river` | 1 | 0 | 1 | `btc` |
| `rosenbridge` | 1 | 0 | 1 | `btc` |
| `ssiprotocol` | 1 | 0 | 1 | `btc` |
| `unitbtc` | 1 | 0 | 1 | `btc` |
| `xlink btc lst` | 1 | 0 | 1 | `btc` |
| `xrgb` | 1 | 0 | 1 | `btc` |

</details>

### Investment firm

<details>
<summary>22 entities · 91 records</summary>

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `digital finance group` | 8 | 0 | 2 | `arb` |
| `fenbushi capital` | 7 | 0 | 3 | `eth` |
| `jump capital` | 7 | 0 | 3 | `eth` |
| `defiance capital` | 6 | 0 | 2 | `eth` |
| `pantera capital` | 6 | 0 | 1 | `eth` |
| `polychain capital` | 6 | 0 | 1 | `eth` |
| `arca` | 5 | 0 | 3 | `eth` |
| `fbg capital` | 5 | 0 | 2 | `eth` |
| `a16z` | 4 | 0 | 1 | `eth` |
| `abraxas capital` | 4 | 0 | 1 | `eth` |
| `arrington xrp capital` | 4 | 0 | 1 | `eth` |
| `digital currency group` | 4 | 0 | 1 | `eth` |
| `framework ventures` | 4 | 0 | 2 | `eth` |
| `mechanism capital` | 4 | 0 | 2 | `eth` |
| `ngc ventures` | 4 | 0 | 3 | `eth` |
| `blockchain capital` | 3 | 0 | 1 | `eth` |
| `dragonfly capital` | 3 | 0 | 1 | `eth` |
| `hashkey capital` | 3 | 0 | 3 | `arb` |
| `axia8 venture` | 1 | 0 | 1 | `eth` |
| `binance labs` | 1 | 0 | 1 | `eth` |
| `brevan howard digital` | 1 | 0 | 1 | `eth` |
| `sequoia capital` | 1 | 0 | 1 | `eth` |

</details>

### Technology company

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `animoca brands` | 5 | 0 | 2 | `eth` |
| `consensys` | 4 | 0 | 2 | `eth` |

### Market maker

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `dwf labs` | 4 | 0 | 2 | `eth` |
| `gsr` | 3 | 0 | 3 | `arb` |

### Government

| Entity label | Records | Change | Chains | Top chain |
| --- | ---: | ---: | ---: | ---: |
| `el salvador` | 1 | 0 | 1 | `btc` |

## Counting rules

- **Record** means one stored combination of address, chain and entity. All records in both snapshots were active.
- **Distinct address strings** count exact stored values once across all chains. A repeated string can refer to different accounts on different chains. These counts do not measure unique people or wallets.
- **Multiple entities** means a single chain and address pair has more than one entity ID. Neither release contains such a pair. External sources may still disagree.
- **Change** compares the two signed snapshots. Names and categories were stable across the compared releases. The comparison ignores internal row IDs.
- **Share** uses all records in the current snapshot unless the column specifies additions. Percentages are rounded independently.

To reproduce these counts on [schema v5](README.md#get-the-database), run both queries on the compact table behind the `addresses` view.

```sql
SELECT COUNT(DISTINCT address) AS distinct_address_strings
FROM address_entries;

SELECT COUNT(*) AS records,
       COUNT(DISTINCT chain) AS chain_codes,
       COUNT(DISTINCT entity_id) AS entities
FROM address_entries;
```

[Dataset guide](README.md) · [Release history](https://github.com/randomfish-svg/Open-Blockchain-AML-Data/releases) · [Attribution and reuse](ATTRIBUTION.md) · [Back to top](#address-label-coverage)
