#!/bin/bash
# Setup script for Sentinel GUI Dashboard

echo "=========================================="
echo "   SENTINEL GUI - Installation Script   "
echo "=========================================="
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "✨ Activating virtual environment..."
source venv/bin/activate

# Install Flask
echo "⬇️  Installing Flask..."
pip install flask

echo ""
echo "=========================================="
echo "   ✅ Installation Complete!"
echo "=========================================="
echo ""
echo "To run the Sentinel GUI Dashboard:"
echo ""
echo "  1. Activate the virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Start the server:"
echo "     python3 sentinel_server.py"
echo ""
echo "  3. Open your browser:"
echo "     http://localhost:5000"
echo ""
echo "=========================================="
