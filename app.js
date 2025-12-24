const express = require("express");
const app = express();

// Home route
app.get("/", (req, res) => {
  res.send("📚 Welcome to Mehwish's Book Project!");
});

// Example route for your book content
app.get("/book", (req, res) => {
  res.send("This is your custom book project page powered by Node.js + Qwen.");
});

// Start server (only once!)
app.listen(4000, () => {
  console.log("✅ Book project running on http://localhost:4000");
});



