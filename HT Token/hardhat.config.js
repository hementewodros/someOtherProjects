require("@nomicfoundation/hardhat-toolbox");

module.exports = {
  solidity: "0.8.20",
  networks: {
    sepolia: {
      url: "https://eth-sepolia.g.alchemy.com/v2/ngbyiD0hgstP7bhFWsCya13QwhmGeA_O",
      accounts: ["3439c60074c3735732f370c6d2e6164750587b062315f41d5b2917457d53c7bd"]
    }
  },
  etherscan: {
    apiKey: "RWIXE2JPPHRYZJ4W8YGBQ3AYDPR5ZPIRSI"
  }
};
