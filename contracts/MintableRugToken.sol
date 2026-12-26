// SPDX-License-Identifier: MIT
pragma solidity 0.8.20;

contract MintableRugToken {
    string public constant name = "Mintable Rug Token";
    string public constant symbol = "RUG";
    mapping(address => uint256) public balanceOf;
    uint256 public totalSupply;

    // Deliberately unrestricted: anyone can inflate supply and dilute holders.
    function mint(address to, uint256 amount) external {
        balanceOf[to] += amount;
        totalSupply += amount;
    }
}
