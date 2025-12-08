.PHONY: up demo down clean test logs status

up:
	docker-compose build
	docker-compose up -d
	@echo "System starting... wait 30 seconds"
	@sleep 30
	@echo "Dashboard: http://localhost:5000 | Web App: http://localhost:8080"

demo:
	@echo "=== DEMO START ==="
	@echo "1. Showing running containers..."
	docker-compose ps
	@echo ""
	@echo "2. Simulating normal traffic..."
	curl -s http://localhost:8080 || echo "Web app check completed"
	@echo ""
	@echo "3. Simulating attack traffic..."
	docker-compose exec -T monitor python -c "import subprocess; subprocess.run(['nmap', '-p', '80,8080,5000', 'webapp'], timeout=10, capture_output=True)"
	@echo ""
	@echo "4. Checking dashboard alerts..."
	curl -s http://localhost:5000/api/alerts || echo "Alerts check completed"
	@echo "=== DEMO END ==="

test:
	@echo "Running unit tests..."
	cd monitor && python -m pytest test_dashboard.py -v

down:
	docker-compose down

clean:
	docker-compose down -v
	docker system prune -f

logs:
	docker-compose logs -f

status:
	docker-compose ps