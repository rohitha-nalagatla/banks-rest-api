def test_get_banks(client, sample_data):
    rv = client.get('/api/banks')
    assert rv.status_code == 200
    data = rv.get_json()
    assert isinstance(data, list)
    assert any(b['name'] == 'Test Bank' for b in data)


def test_get_branches(client, sample_data):
    bank = sample_data['bank']
    rv = client.get(f'/api/branches?bank_id={bank.id}')
    assert rv.status_code == 200
    data = rv.get_json()
    assert isinstance(data, list)
    assert any(br['ifsc'] == 'TEST0001' for br in data)


def test_get_branch_by_ifsc(client, sample_data):
    rv = client.get('/api/branch?ifsc=TEST0001')
    assert rv.status_code == 200
    data = rv.get_json()
    assert data['ifsc'] == 'TEST0001'
    assert data['bank']['name'] == 'Test Bank'

def test_get_branches_bank_id_not_found(client):
    rv = client.get('/api/branches?bank_id=999')
    assert rv.status_code == 404
    data = rv.get_json()
    assert isinstance(data, dict)
    assert 'error' in data
    assert data['error'] == 'Bank not found'