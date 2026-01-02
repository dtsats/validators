"""Test Extra."""
import validators
import pytest
# =====================
# Email Tests
# =====================

def test_email_valid_simple():
    assert validators.email("test@example.com")

def test_email_valid_subdomain():
    assert validators.email("user@mail.example.com")

def test_email_invalid_double_at():
    assert not validators.email("user@@example.com")

def test_email_invalid_empty():
    assert not validators.email("")

def test_email_valid_plus_sign():
    assert validators.email("user+test@example.com")


# =====================
# URL Tests
# =====================
def test_url_valid_https():
    assert validators.url("https://example.com")

def test_url_valid_ftp():
    assert validators.url("ftp://fileserver.com")

def test_url_invalid_no_scheme():
    assert not validators.url("example.com")

def test_url_invalid_empty():
    assert not validators.url("")


# =====================
# Domain Tests
# =====================
def test_domain_valid_simple():
    assert validators.domain("example.com")

def test_domain_invalid_start_dash():
    assert not validators.domain("-bad.com")

def test_domain_invalid_double_dot():
    assert not validators.domain("example..com")

def test_domain_invalid_empty():
    assert not validators.domain("")

def test_domain_valid_subdomain():
    assert validators.domain("mail.example.com")
