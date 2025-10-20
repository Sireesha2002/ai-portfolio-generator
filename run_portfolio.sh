#!/bin/bash
# Clear terminal and run portfolio generator

echo "🧹 Clearing terminal..."
clear

echo "🎨 AI Portfolio Generator"
echo "========================="
echo ""

# Kill any existing servers on common ports
echo "🛑 Stopping any existing servers..."
pkill -f "python -m http.server" 2>/dev/null || true
pkill -f "build_portfolio.py" 2>/dev/null || true

echo "✅ Ready to generate your portfolio!"
echo ""
echo "Choose your method:"
echo "1. Interactive mode (recommended)"
echo "2. Command line mode"
echo "3. Web interface"
echo ""
echo "Running interactive mode..."
echo ""

# Run interactive mode
python build_portfolio.py --interactive


