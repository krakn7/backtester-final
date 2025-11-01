import backtrader as bt

class MovingAverageCrossover(bt.Strategy):
    params = (('fast_period', 50), ('slow_period', 200),)
    def __init__(self):
        self.sma_fast = bt.indicators.SimpleMovingAverage(self.data.close, period=self.p.fast_period)
        self.sma_slow = bt.indicators.SimpleMovingAverage(self.data.close, period=self.p.slow_period)
        self.values = []
    def next(self):
        self.values.append((self.data.datetime.date(0).isoformat(), self.broker.getvalue()))
        if not self.position and self.sma_fast[0] > self.sma_slow[0]:
            self.buy()
        elif self.position and self.sma_fast[0] < self.sma_slow[0]:
            self.sell()
