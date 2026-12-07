class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        if amount <= 0:
            print('Please enter a positive non-zero amount.')
            return
        
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if amount <= 0:
            print('Please enter a positive non-zero amount.')
            return False

        if not self.check_funds(amount):
            print('Insufficient funds.')
            return False
        
        self.ledger.append({'amount': amount * (-1), 'description': description})
        return True

    def get_balance(self):
        balance = 0
        for entry in self.ledger:
            balance += entry['amount']
        
        return balance

    def transfer(self, amount, receiver):
        if not self.check_funds(amount):
            print('Insufficient funds.')
            return False

        self.withdraw(amount, description=f'Transfer to {receiver.name}')
        receiver.deposit(amount, description=f'Transfer from {self.name}')
        return True

    def check_funds(self, amount):
        balance = self.get_balance()
        if amount > balance:
            return False
        else:
            return True

    def __str__(self):
        title = self.name.center(30, '*')

        lines = []
        for entry in self.ledger:
            description = entry['description'][:23]
            amount = f"{entry['amount']:.2f}"
            lines.append(f"{description:<23}{amount:>7}")

        total = f"Total: {self.get_balance():.2f}"
        return '\n'.join([title, *lines, total])
        

def create_spend_chart(categories):
    spent = [
        -sum(e['amount'] for e in c.ledger if e['amount'] < 0)
        for c in categories
    ]
    total = sum(spent)

    percentages = [int(s / total * 100) // 10 * 10 for s in spent]

    lines = ['Percentage spent by category']

    for level in range(100, -1, -10):
        row = f'{level:>3}|'
        for p in percentages:
            row += ' o ' if p >= level else '   '
        lines.append(row + ' ')

    lines.append('    ' + '-' * (3 * len(categories) + 1))

    names = [c.name for c in categories]
    longest = max(len(n) for n in names)
    for i in range(longest):
        row = '    '
        for n in names:
            row += f' {n[i]} ' if i < len(n) else '   '
        lines.append(row + ' ')

    return '\n'.join(lines)