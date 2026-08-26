def test_fourth():
    names=["sheela","sneha","shilpa"]
    assert "sheela" in names

    users={"sheela":30,"sneha":40,"shilpa":50}
    assert users["sheela"]==30

    users1={"sheela":30,"sneha":40,"shilpa":50}
    users2={"sheela":30,"sneha":40,"shilpa":60}
    assert users1==users2

def test_string_assertions():
    name="sheela"
    assert name.upper()=="SHEELA"
    assert name.lower()=="sheela"
    assert name.startswith("she")
    assert name.endswith("la")

