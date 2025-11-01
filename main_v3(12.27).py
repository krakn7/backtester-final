import backtrader as bt
import csv
from moving_average_crossover import MovingAverageCrossover
from rsi_strategy import RSI_Strategy
from buy_and_hold import BuyAndHold

data = bt.feeds.GenericCSVData(
    dataname='sp500_data.csv',
    datetime=0,
    dtformat='%Y-%m-%d',
    open=1, high=2, low=3, close=4, volume=5,
    openinterest=-1
)

strategies = [
    ('ma_crossover', MovingAverageCrossover),
    ('rsi', RSI_Strategy),
    ('buy_hold', BuyAndHold)
]

for name, Strat in strategies:
    cerebro = bt.Cerebro()
    cerebro.broker.setcash(100000)
    cerebro.adddata(data)
    cerebro.addstrategy(Strat)
    cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe')
    cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
    results = cerebro.run()
    strat = results[0]
    final_val = cerebro.broker.getvalue()
    sharpe_ratio = strat.analyzers.sharpe.get_analysis().get('sharperatio', 0.0)
    max_dd = strat.analyzers.drawdown.get_analysis()['max.drawdown'] * 100
    with open(f'{name}_daily.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'PortfolioValue'])
        for date, value in strat.values:
            writer.writerow([date, f"{value:.2f}"])
    with open(f'{name}_summary.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Metric', 'Value'])
        writer.writerow(['FinalPortfolioValue', f"{final_val:.2f}"])
        writer.writerow(['SharpeRatio', f"{sharpe_ratio:.4f}"])
        writer.writerow(['MaxDrawdown(%)', f"{max_dd:.2f}"])
