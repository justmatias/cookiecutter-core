import os

# Settings load when the package is first imported, before any fixture can run.
os.environ["ENVIRONMENT"] = "testing"
