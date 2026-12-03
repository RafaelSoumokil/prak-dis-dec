import grpc

import service_pb2
import service_pb2_grpc


def tampilkan_pegawai(stub, pegawai_id):
    request = service_pb2.PegawaiRequest(id=pegawai_id)
    try:
        response = stub.GetPegawai(request)
        print(f"id             : {response.id}")
        print(f"kode_golongan  : {response.kode_golongan}")
        print(f"nama           : {response.nama}")
        print(f"aktif          : {response.aktif}")
        print(f"rating_kinerja : {response.rating_kinerja:.2f}")
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")


def run_client():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.PegawaiServiceStub(channel)

        print("== Request id = 4 (ada) ==")
        tampilkan_pegawai(stub, 4)

        print("\n== Request id = 99 (tidak ada) ==")
        tampilkan_pegawai(stub, 99)


if __name__ == "__main__":
    run_client()
