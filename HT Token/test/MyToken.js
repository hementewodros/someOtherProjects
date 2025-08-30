const { expect } = require("chai");

describe("MyToken", function () {
  let Token, token, owner, addr1;

  beforeEach(async function () {
    [owner, addr1] = await ethers.getSigners();
    Token = await ethers.getContractFactory("MyToken");
    token = await Token.deploy(1000000);
    await token.waitForDeployment();
  });

  it("should assign total supply to owner", async function () {
    const ownerBalance = await token.balanceOf(owner.address);
    const total = await token.totalSupply();
    expect(ownerBalance).to.equal(total);
  });

  it("should transfer tokens", async function () {
    await token.transfer(addr1.address, 500);
    const balance = await token.balanceOf(addr1.address);
    expect(balance).to.equal(500);
  });
});
