# tests/test_send_email.py

import pytest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from send_email import send_email_now


def test_send_email_success():
    # Create a fake SMTP server
    with patch("send_email.smtplib.SMTP") as mock_smtp:

        # This is the object returned by:
        # with smtplib.SMTP(...) as server:
        mock_server = MagicMock()
        mock_smtp.return_value.__enter__.return_value = mock_server

        send_email_now(
            subject="Payment Reminder",
            receiver_email="john@example.com",
            client_name="John Doe",
            due_date="31 July 2026",
            invoice_no="INV-001",
            amount="50",
        )

        # Verify SMTP connection was created
        mock_smtp.assert_called_once()

        # Verify TLS was started
        mock_server.starttls.assert_called_once()

        # Verify login occurred
        mock_server.login.assert_called_once()

        # Verify an email was sent
        mock_server.send_message.assert_called_once()