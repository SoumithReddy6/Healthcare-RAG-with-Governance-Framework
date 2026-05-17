from healthcare_rag_governance.pii import contains_unmasked_pii, mask_pii


def test_masks_common_hipaa_style_identifiers():
    result = mask_pii("Patient John Smith was born on 01/03/1975 and called 410-555-0199.")

    assert "[NAME]" in result.text
    assert "[DATE]" in result.text
    assert "[PHONE]" in result.text
    assert not contains_unmasked_pii(result.text)


def test_masks_email_mrn_and_address():
    result = mask_pii("Email maria.lee@example.com for MRN 12345678 at 742 Evergreen Terrace.")

    assert "[EMAIL]" in result.text
    assert "[MRN]" in result.text
    assert "[ADDRESS]" in result.text
    assert not contains_unmasked_pii(result.text)
