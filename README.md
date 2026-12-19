## Grizzly-CLI

<center>
<img src="./grizzly-cli-logo.png" width=200 height=200 />
</center>

A cli-tool for generating activation numbers for services, managing the account balance and activating numbers from [GrizzlySMS](https://grizzlysms.com) service.


### Why to build it ?

- quicker access to the data you're interested in like e.g. price for a number from a specific country for a service you're interested in (instead of scrolling you provide specific arguments and get immediate output and even detailed response)

### Why would one use grizzly-cli ?

`grizzly-cli` tool has been build to facilitate browsing for the best deals for the service
you are interested in. This tool can provide you detailed informations like the vendors offers and amount of phone numbers, which you can then specify while requesting a phone number.

### Installation 

To install the project you have to clone the github repo and run following commands in the command-line

```bash
git clone https://github.com/fr0Sty-d3r-sch2nem4nn/grizlly-sms-cli.git
cd grizlly-sms-cli
```
### Setup

Once having installed the tool, you have to setup python virtual environment. Run the following commands once you're in the project-directory.

```bash
python3 -m venv .venv # creates python virtual environment
source .venv/bin/activate # activates and moves you to the virtual environment
pip install -e . # installs project-required dependencies
```

If everything goes successfull, run the following command
```bash
grizlly-cli --help
```

### Usage

Once you've setup the project virtual environment correctly, you can see the following options being available as you run `grizlly-cli --help`:

```bash
$ grizlly-cli --help
usage: grizlly-cli [-h] [--version] Available subcommands: ...

A tool for usage of grizzlysms.com in CLI, designed for terminal-adept users who want quick information about the service offered by grizzly-sms

options:
  -h, --help            show this help message and exit
  --version, -v         show program's version number and exit

  Available subcommands:
    init (i)            Initalizes the .env file or overwrites it once created.
    topup-wallet (tw)   Generates an address which you can use to replenish your Grizzly SMS balance with.
    balance (bal)       Displays user's current balance in USD in GrizzlySMS.
    service-list (sl)   Displays all available services in GrizzlySMS.
    country-list (cl)   Displays all available countries in GrizzlySMS which you can get phone number for your services from.
    active-activations (aa)
                        Displays all active phone-number orders.
    get-service-price (gsp)
                        Displays detailed information on the service prices
    request-number (rn)
                        Request a number
    get-status (gs)     Display activation status of the phone-number order.
    change-status (chs)
                        Sends a request for a phone number for specific service.
```

**PROJECT IS CURRENTLY UNDER CONSTRUCTION ! THE DOCUMENTATION IS NOT COMPLETE YET.**

## Donations

If you would like to say a tiny thank you to our work, we would be over the moon if you donate us, below you see the options you could donate us by:

Monero (XMR):
`4AZsXGX5PmnQsotKi7KydVTyfhrNcqRzeKW4yG3pJ3kbjQJJ9ntCpDY75XKSchKiyUJWv3UjwNFyt8U8cU7zJt9fNhmcstF`

Ethereum (ETH):
`0x998d94002eAe519aDBb25c1380e0d8b4276F781B`

Bitcoin (BTC):
`1BTcv4TutyPA1vRsxEch6yL5nAkXKxs4hM`

Solana (SOL):
`JAGenrdv7JxTLUaBKP77u9mEtpY6iDAYA2aesQTfT2eM`


## License
MIT

## Authors
[fr0Sty-d3r-sch2nem4nn](https://github.com/fr0Sty-d3r-sch2nem4nn)
[r4ns0mCaT](https://github.com/r4ns0mCaT)