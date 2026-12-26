// SPDX-License-Identifier: MIT
pragma solidity 0.8.20;

contract HoneypotToken {
    string public constant name = "Honeypot Token";
    string public constant symbol = "HONEY";
    uint8 public constant decimals = 18;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => bool) public blacklisted;
    address public owner;

    constructor() {
        owner = msg.sender;
        balanceOf[msg.sender] = 1_000_000 ether;
    }

    function setBlacklist(address account, bool value) external {
        require(msg.sender == owner, "owner only");
        blacklisted[account] = value;
    }

    function approve(address spender, uint256 amount) external returns (bool) {
        allowance[msg.sender][spender] = amount;
        return true;
    }

    function transfer(address to, uint256 amount) external returns (bool) {
        require(!blacklisted[msg.sender], "blacklisted sender");
        require(!blacklisted[to], "blacklisted recipient");
        require(balanceOf[msg.sender] >= amount, "balance");
        balanceOf[msg.sender] -= amount;
        balanceOf[to] += amount;
        return true;
    }
}
