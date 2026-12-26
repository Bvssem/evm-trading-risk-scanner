// SPDX-License-Identifier: MIT
pragma solidity 0.8.20;

contract PauseTradingToken {
    string public constant name = "Pause Trading Token";
    string public constant symbol = "PAUSE";
    mapping(address => uint256) public balanceOf;
    address public owner;
    bool public tradingPaused;

    constructor() { owner = msg.sender; balanceOf[msg.sender] = 1_000_000 ether; }

    function setTradingPaused(bool paused) external {
        require(msg.sender == owner, "owner only");
        tradingPaused = paused;
    }

    function transfer(address to, uint256 amount) external returns (bool) {
        require(!tradingPaused, "trading paused");
        require(balanceOf[msg.sender] >= amount, "balance");
        balanceOf[msg.sender] -= amount;
        balanceOf[to] += amount;
        return true;
    }
}
