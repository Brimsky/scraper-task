<?php

namespace App\Console\Commands;

use Illuminate\Console\Command;
use Illuminate\Support\Facades\Process;
use Illuminate\Support\Facades\Log;

class ScrapeHackerNews extends Command
{

    protected $signature = 'scrape:hackernews {--timeout=300 : Timeout in seconds (default: 5 minutes)}';


    protected $description = 'Scrape Hacker News frontpage and store articles in database';


    public function handle()
    {
        $this->info('Starting Hacker News scraper...');
        
        $timeout = (int) $this->option('timeout');
        
        try {
            $dockerCheck = Process::run('docker ps');
            if (!$dockerCheck->successful()) {
                $this->error('Docker is not running. Please start Docker first.');
                return Command::FAILURE;
            }
            
            $containerCheck = Process::run('docker compose ps python.scraper');
            if (strpos($containerCheck->output(), 'Up') === false) {
                $this->warn('Python scraper container is not running. Starting it...');
                $startContainer = Process::run('docker compose up -d python.scraper');
                if (!$startContainer->successful()) {
                    $this->error('Failed to start Python scraper container');
                    return Command::FAILURE;
                }
                
                sleep(5);
            }
            
            $this->info('Running Python scraper...');
            $this->line('');
            
            $result = Process::timeout($timeout)
                ->run('docker compose exec -T python.scraper python scraper.py');
            
            $this->line($result->output());
            
            if ($result->successful()) {
                $this->info('');
                $this->info('Hacker News scraping completed successfully! +++');
                Log::info('Hacker News scraper completed successfully');
                return Command::SUCCESS;
            } else {
                $this->error('');
                $this->error('Hacker News scraping failed! ---');
                $this->error('Error output: ' . $result->errorOutput());
                Log::error('Hacker News scraper failed', [
                    'exit_code' => $result->exitCode(),
                    'error_output' => $result->errorOutput()
                ]);
                return Command::FAILURE;
            }
            
        } catch (\Exception $e) {
            $this->error('An error occurred: ' . $e->getMessage());
            Log::error('Hacker News scraper command error', [
                'error' => $e->getMessage(),
                'trace' => $e->getTraceAsString()
            ]);
            return Command::FAILURE;
        }
    }
}
