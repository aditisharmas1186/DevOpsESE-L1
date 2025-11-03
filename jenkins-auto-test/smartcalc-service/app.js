const express = require('express');
const app = express();


app.get('/calc', (req, res) => {
  const { op, a, b } = req.query;

  if (!op || isNaN(a) || isNaN(b)) {
    return res.status(400).send('Please provide valid op, a, and b parameters');
  }

  const numA = parseFloat(a);
  const numB = parseFloat(b);
  let result;

  switch (op) {
    case 'add':
      result = numA + numB;
      break;
    case 'sub':
      result = numA - numB;
      break;
    case 'mul':
      result = numA * numB;
      break;
    case 'div':
      if (numB === 0) return res.status(400).send('Division by zero is not allowed');
      result = numA / numB;
      break;
    default:
      return res.status(400).send('Invalid operation. Use add, sub, mul, or div.');
  }

  res.json({
    operation: op,
    a: numA,
    b: numB,
    result
  });
});

// Default route
app.get('/', (req, res) => {
  res.send('Welcome to SmartCalc API 🧮 Use /calc?op=add&a=5&b=3');
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`SmartCalc running on port ${PORT}`));

module.exports = app;
